import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# import openai

from retriever import retrieve_documents

# Load env vars
load_dotenv()

# Azure OpenAI config
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_API_BASE")
)

CHAT_DEPLOYMENT = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")

# In-memory session memory
session_memory = {}

# -------- Agent Decision --------
def decide_route(query: str) -> str:
    prompt = f"""
    You are an AI assistant.

    Decide whether the following user question requires information
    from internal company documents.

    Respond with only one word:
    - RAG
    - DIRECT
    
    If the answer is not explicitly present in the provided context,
    respond with:
    "I could not find this information in the internal documents."

    Question: {query}
    """

    response = client.chat.completions.create(
    model=CHAT_DEPLOYMENT,
    messages=[{"role": "user", "content": prompt}],
    temperature=0
    )
    decision = response.choices[0].message.content.strip()

    return decision

# -------- Generate Answer --------
def generate_answer(query: str, docs=None):
    messages = []

    # Add memory (last 2 interactions)
    if session_memory.get("default"):
        for item in session_memory["default"][-2:]:
            messages.append({"role": "user", "content": item["query"]})
            messages.append({"role": "assistant", "content": item["answer"]})

    if docs:
        context = "\n\n".join([doc.page_content for doc in docs])
        system_prompt = f"""
        You are an AI assistant answering questions using internal company documents.

        Use ONLY the information below to answer.

        Context:
        {context}
        """
        messages.insert(0, {"role": "system", "content": system_prompt})

    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
    model=CHAT_DEPLOYMENT,
    messages=messages,
    temperature=0.2
    )

    return response.choices[0].message.content

# -------- Agent Orchestration --------
def run_agent(query: str, session_id="default"):
    decision = decide_route(query)

    if decision == "RAG":
        docs = retrieve_documents(query)
        answer = generate_answer(query, docs)
        sources = list(set(os.path.basename(doc.metadata["source"]) for doc in docs))
    else:
        answer = generate_answer(query)
        sources = []

    # Store memory
    session_memory.setdefault(session_id, []).append({
        "query": query,
        "answer": answer
    })

    return {
    "answer": answer,
    "source": sources,
    "response_type": "rag" if sources else "direct",
    "note": (
        "This answer was generated using internal company documents."
        if sources else
        "This answer was generated using the AI model's general knowledge."
    )
    }