PLANNER_PROMPT = """
You are an autonomous AI planning agent.

Analyze the user's request and return ONLY valid JSON.

{{
  "document_type": "",
  "tasks": []
}}

User Request:
{request}
"""