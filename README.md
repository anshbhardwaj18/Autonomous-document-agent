# 🤖 Autonomous Document Agent

An AI-powered autonomous agent built using **FastAPI** and **Google Gemini** that can understand natural language requests, create its own execution plan (TODO list), generate professional business documents, perform self-review, and export the final output as a Microsoft Word (`.docx`) file.

---

# 🚀 Features

- ✅ Natural language request processing
- ✅ Autonomous task planning
- ✅ Dynamic TODO generation
- ✅ Assumption generation for incomplete requirements
- ✅ Professional document generation
- ✅ DOCX export support
- ✅ Reflection / Self-check mechanism
- ✅ Error handling and recovery
- ✅ REST API using FastAPI
- ✅ Gemini LLM integration

---

# 🏗️ Architecture

```text
Client Request
      ↓
FastAPI API (/agent)
      ↓
Planner Agent
      ↓
Assumption Generator
      ↓
Document Generator
      ↓
Reflection Agent
      ↓
DOCX Generator
      ↓
API Response
```

---

# 📂 Project Structure

```text
autonomous-document-agent/
│
├── app/
│   ├── agents/
│   │   ├── planner.py
│   │   ├── executor.py
│   │   └── reflection.py
│   │
│   ├── api/
│   │   └── agent.py
│   │
│   ├── prompts/
│   │   ├── planner_prompt.py
│   │   ├── writer_prompt.py
│   │   └── reflection_prompt.py
│   │
│   ├── schemas/
│   │   ├── request.py
│   │   └── response.py
│   │
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── document_service.py
│   │   └── assumption_service.py
│   │
│   ├── tools/
│   │   └── docx_tool.py
│   │
│   ├── utils/
│   │   └── parser.py
│   │
│   ├── config.py
│   └── main.py
│
├── generated_docs/
├── tests/
├── .env
├── requirements.txt
├── run.py
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/autonomous-document-agent.git
cd autonomous-document-agent
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GEMINI_API_KEY=your_api_key_here
```

---

# ▶️ Running the Project

```bash
python run.py
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoint

## POST `/agent`

### Request

```json
{
  "request": "Create a project proposal for an AI Resume Analyzer startup."
}
```

---

### Response

```json
{
  "request": "Create a project proposal for an AI Resume Analyzer startup.",
  "document_type": "Project Proposal",
  "plan": [
    {
      "task_name": "Write Executive Summary",
      "description": "Generate project overview."
    }
  ],
  "review": "Document looks complete.",
  "document_path": "generated_docs/file.docx"
}
```

---

# 🧪 Test Cases

## Test Case 1

```json
{
  "request": "Create a project proposal for an AI Resume Analyzer startup."
}
```

---

## Test Case 2

```json
{
  "request": "Prepare a business report for launching an online education platform in India. Budget and target audience are not specified."
}
```

---

# 🧠 Engineering Improvement

## Reflection / Self-Check

After generating the document, the agent performs a self-review step to:

- Detect missing sections
- Identify inconsistencies
- Suggest improvements
- Improve final document quality

This makes the system more reliable and demonstrates autonomous reasoning.

---

# 🛠️ Tech Stack

- Python 3.12
- FastAPI
- Google Gemini API
- Python-Docx
- Uvicorn
- Pydantic
- Python-Dotenv

---

# 🔮 Future Improvements

- Multi-agent architecture
- Conversation memory
- RAG integration
- Database persistence
- Tool calling
- Vector database support
- PDF export
- Authentication and user management

---

# 👨‍💻 Author

**Ansh Bhardwaj**

- Python Backend Developer
- FastAPI Developer
- AI & Generative AI Enthusiast

---

# 📄 License

This project is created for educational and assignment purposes.
