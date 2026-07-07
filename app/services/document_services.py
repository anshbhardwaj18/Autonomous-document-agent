from app.services.llm_services import generate_response
from app.prompts.writer_prompts import WRITER_PROMPT


def generate_document(
        user_request: str,
        document_type: str,
        assumptions: list
):
    prompt = WRITER_PROMPT.format(
        document_type=document_type,
        request=user_request,
        assumptions="\n".join(assumptions)
    )

    return generate_response(prompt)