
from openai import OpenAI
from dotenv import load_dotenv
import os

from retriever import load_documents
from test_embedding import create_embedding
from similarity import cosine_similarity

load_dotenv()

documents = load_documents()

if not documents:
    raise RuntimeError("No documents found in Knowledge folder!")

document_embeddings = {}

for filename, content in documents.items():
    document_embeddings[filename] = create_embedding(content)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def get_answer(user_input, history):

    question_embedding = create_embedding(user_input)

    score_docs = []

    for filename, embedding in document_embeddings.items():

        score = cosine_similarity(
            question_embedding,
            embedding
        )

        score_docs.append((score, filename))

    score_docs.sort(reverse=True)

    if score_docs and score_docs[0][0] > 0.35:

        context = ""

        for score, filename in score_docs[:2]:

            context += f"\nDocument: {filename}\n"
            context += documents[filename]
            context += "\n\n"

        system_prompt = f"""
        You are a helpful Mall AI Assistant.

        Answer using only the information
        provided in the context.

        If the answer is not available in the
        context, say that you don't have
        that information.

        Context:
        {context}
        """

    else:

        system_prompt = """
        You are a Mall AI Assistant.

        Answer only mall-related questions.

        If the question is unrelated to the mall,
        politely say that you can only answer
        mall-related questions.
        """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    return response.choices[0].message.content
