
from ollama import chat


def ask_pdf_question(pdf_text: str, question: str) -> str:
    """Answer questions using extracted PDF content."""

    if not pdf_text.strip():
        raise ValueError("PDF content is empty.")

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a PDF research assistant. "
                    "Answer questions only using the provided PDF content. "
                    "If the answer is not available in the document, "
                    "clearly say that the information was not found. "
                    "Do not invent facts."
                )
            },
            {
                "role": "user",
                "content": (
                    f"PDF CONTENT:\n{pdf_text[:30000]}\n\n"
                    f"QUESTION:\n{question}"
                )
            }
        ]
    )

    return response.message.content
