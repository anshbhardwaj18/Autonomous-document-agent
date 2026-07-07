from docx import Document
import uuid
import os


def create_docx(content: str):

    os.makedirs(
        "generated_docs",
        exist_ok=True
    )

    doc = Document()

    for line in content.split("\n"):
        line = line.strip()

        if not line:
            continue

        doc.add_paragraph(line)

    file_name = (
        f"generated_docs/{uuid.uuid4()}.docx"
    )

    doc.save(file_name)

    return file_name