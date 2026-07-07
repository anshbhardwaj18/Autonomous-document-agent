from app.agents.planner import create_plan
from app.agents.reflection import review_document
from app.services.assumption_services import (
    generate_assumptions
)
from app.services.document_services import (
    generate_document
)
from app.tools.docx_tool import create_docx


def execute(user_request: str):

    plan = create_plan(user_request)

    assumptions = generate_assumptions(
        user_request
    )

    document = generate_document(
        user_request,
        plan["document_type"],
        assumptions
    )
    review = review_document(document)

    file_path = create_docx(
        document
    )

    return {
        "request": user_request,
        "document_type":
            plan["document_type"],
        "plan":
            plan["tasks"],
        "review": review,
        "document_path":
            file_path
    }