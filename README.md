# 🤖 Autonomous Document Agent

An AI-powered autonomous agent built using **FastAPI**, **Google Gemini**, and **Streamlit** that can understand natural language requests, autonomously create an execution plan (TODO list), generate professional business documents, review its own output, and export the final document as a Microsoft Word (`.docx`) file.

---

# 🚀 Features

- ✅ Natural language request processing
- ✅ Autonomous task planning
- ✅ Dynamic TODO generation
- ✅ Assumption generation for incomplete requirements
- ✅ Professional business document generation
- ✅ DOCX export support
- ✅ Reflection / Self-check mechanism
- ✅ Error handling and recovery
- ✅ FastAPI REST API
- ✅ Streamlit Web UI
- ✅ Gemini LLM integration

---

# 🏗️ Architecture

```text
Streamlit UI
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
API Response + Downloadable Document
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
├── streamlit_app.py
├── run.py
├── requirements.txt
├── .env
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
GEMINI_API_KEY=your_gemini_api_key
```

---

# ▶️ Running the FastAPI Server

```bash
python run.py
```

FastAPI Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🖥️ Running Streamlit UI

```bash
streamlit run streamlit_app.py
```

Streamlit URL:

```text
http://localhost:8501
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
  "request": "Create a product specification document for a food delivery app for college students. Budget is limited and some requirements are missing, make reasonable assumptions."
}
```

---

# 🧠 Engineering Improvement

## Reflection / Self-Check

After generating the document, the agent performs a self-review step to:

- Detect missing sections
- Identify inconsistencies
- Suggest improvements
- Improve overall document quality

This demonstrates autonomous reasoning and improves reliability.

---

# 🛠️ Tech Stack

- Python 3.12
- FastAPI
- Streamlit
- Google Gemini API
- Python-Docx
- Uvicorn
- Pydantic
- Python-Dotenv
- Requests

---

# 🔮 Future Improvements

- Multi-agent architecture
- Conversation memory
- RAG integration
- Database persistence
- Tool calling
- PDF export
- Authentication & user management
- Vector database support

---

# 👨‍💻 Author

**Ansh Bhardwaj**

- Python Backend Developer
- FastAPI Developer
- AI & Generative AI Enthusiast

GitHub: https://github.com/anshbhardwaj18
---

# 📄 License

This project is created for educational and assignment purposes.