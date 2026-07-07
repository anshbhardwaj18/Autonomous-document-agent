# Autonomous Document Agent Architecture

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
Generated Word Document (.docx)
```

## Workflow

1. User enters a request in the Streamlit UI.
2. Streamlit sends a POST request to the FastAPI `/agent` endpoint.
3. Planner Agent generates a TODO list and execution plan.
4. Assumption Generator fills in missing requirements.
5. Document Generator creates the business document using Gemini.
6. Reflection Agent reviews the generated document.
7. DOCX Generator exports the final document as a `.docx` file.
8. The document is returned to the user for download.