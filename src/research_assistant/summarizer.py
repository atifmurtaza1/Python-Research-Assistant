
from ollama import chat


def summarize_text(text: str) -> str:
    """Summarize document text using local Ollama AI."""

    if not text.strip():
        raise ValueError("No text available to summarize.")

    try:
        response = chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional research assistant. "
                        "Summarize documents clearly. Include the main "
                        "purpose, key points, and conclusion. "
                        "Do not invent information."
                    )
                },
                {
                    "role": "user",
                    "content": text[:50000]
                }
            ]
        )

        return response.message.content

    except Exception as error:
        raise RuntimeError(
            f"Ollama summarization failed: {error}"
        ) from error
