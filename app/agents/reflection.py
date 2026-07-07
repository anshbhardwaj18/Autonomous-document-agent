from app.services.llm_services import generate_response

def review_document(document):

    prompt = f"""
    Review the following document.

    Check:
    - Missing sections
    - Incomplete information
    - Formatting issues
    - Business inconsistencies

    Return only suggestions.

    Document:
    {document}
    """

    return generate_response(prompt)