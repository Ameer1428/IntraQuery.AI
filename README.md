# AI Agent with RAG using Azure OpenAI

## 📌 Overview

This project implements an **AI-powered question-answering agent** capable of intelligently responding to user queries by either:

- Answering directly using a Large Language Model (LLM), or  
- Retrieving relevant information from internal documents using **Retrieval-Augmented Generation (RAG)**.

The system is designed to simulate an **enterprise internal knowledge assistant**, such as answering company policy-related questions, while maintaining transparency about how answers are generated.

The application is built using **Python (Flask)**, **Azure OpenAI**, and **FAISS**, and is designed to be deployed on **Azure App Service**.

---

## 🏗️ Architecture Overview

```text
Client
  ↓
POST /ask (Flask API)
  ↓
AI Agent (Decision Layer)
  ├── DIRECT → Azure OpenAI (LLM)
  └── RAG → FAISS Retriever → Azure OpenAI (LLM)
  ↓
Structured JSON Response
```


### Key Design Principle
> *Use retrieval only when the question requires internal or company-specific knowledge.*

---

## 🧠 Key Features

- **AI Agent Decision-Making**
  - Determines whether a query needs document retrieval or can be answered directly.
- **Retrieval-Augmented Generation (RAG)**
  - Uses internal documents as context to generate grounded responses.
- **Tool Calling**
  - Document retrieval is implemented as a callable tool used by the agent.
- **Session-Based Memory**
  - Maintains conversational context per session (in-memory).
- **Response Transparency**
  - Clearly indicates whether the response was generated using documents or general AI knowledge.
- **Source Attribution**
  - Lists document sources when RAG is used.
- **Azure-Ready Deployment**
  - Uses environment variables and is compatible with Azure App Service.

---

## 🧰 Tech Stack

| Layer | Technology |
|-----|-----------|
| Backend API | Flask |
| LLM | Azure OpenAI |
| Embeddings | Azure OpenAI Embeddings |
| Vector Store | FAISS |
| Language | Python 3.10 |
| Deployment | Azure App Service |

---

## 📄 Knowledge Base

The system uses internally defined documents stored as `.txt` files, representing company policies.

Example documents:
- Employee Leave Policy
- Work From Home Policy
- Information Security Policy
- IT Usage Policy

These documents are converted into embeddings and indexed using FAISS.

---

## 🔌 API Specification

### Endpoint
POST /ask

### Request Body
```json
{
  "query": "string",
  "session_id": "optional"
}

Response (DIRECT)
```json
{
  "answer": "string",
  "source": [],
  "response_type": "direct",
  "note": "This answer was generated using the AI model's general knowledge."
}

Response (RAG)
{
  "answer": "string",
  "source": ["leave_policy.txt"],
  "response_type": "rag",
  "note": "This answer was generated using internal company documents."
}

## ⚙️ Setup Instructions (Local)

### 1. Clone the Repository

```bash
git clone <repo-url>
cd IntraQuery.AI
2. Create Virtual Environment
bash
Copy code
python -m venv venv
Activate the virtual environment:

Windows

bash
Copy code
venv\Scripts\activate
Mac / Linux

bash
Copy code
source venv/bin/activate
3. Install Dependencies
bash
Copy code
pip install -r requirements.txt
4. Configure Environment Variables
Create a .env file in the project root:

ini
Copy code
OPENAI_API_KEY=your_key
OPENAI_API_BASE=https://your-resource.openai.azure.com/
OPENAI_API_VERSION=2023-07-01-preview
OPENAI_CHAT_DEPLOYMENT=gpt-4o
OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-large
5. Build Vector Index (One-Time)
bash
Copy code
python build_index.py
6. Run the Application
bash
Copy code
python app.py
API will be available at:

arduino
Copy code
http://127.0.0.1:5000/ask
☁️ Azure Deployment
Platform: Azure App Service (Python)

Secrets stored as Application Settings

FAISS index loaded locally at runtime

Publicly accessible API endpoint

Azure OpenAI used for both chat completions and embeddings

## 🧪 Testing

- `test_retriever.py`  
  Validates document retrieval logic.

- `test_agent.py`  
  Validates agent routing and decision-making logic.

- Manual testing using **curl** or **Postman**.

---

## 🧠 Design Decisions

- **Flask over FastAPI**  
  Chosen for simplicity and sufficient capability for REST-based APIs.

- **FAISS**  
  Lightweight and fast vector store suitable for local embedding-based retrieval.

- **Prompt-Based Agent Routing**  
  Enables transparent and explainable decision logic.

- **In-Memory Session Memory**  
  Adequate for demo-scale and assignment-level applications.

---

## ⚠️ Limitations

- In-memory session storage (not persistent)
- No authentication or role-based access control
- Static document set (no live updates)
- Single-agent architecture

---

## 🚀 Future Improvements

- Replace FAISS with **Azure AI Search**
- Persistent memory using **Redis** or a database
- Authentication and role-based access control
- Document upload and dynamic re-indexing
- Streaming responses
- Confidence scoring and feedback loop

---

## 👤 Author

**Ameer**  
GENAI Engineer
ameerk1428@gmail.com
