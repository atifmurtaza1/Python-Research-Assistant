
import pytest

from research_assistant.qa import ask_pdf_question


def test_empty_pdf_content():
    with pytest.raises(ValueError):
        ask_pdf_question("", "What is Python?")


def test_empty_question():
    with pytest.raises(ValueError):
        ask_pdf_question("Python is a programming language.", "")


def test_whitespace_question():
    with pytest.raises(ValueError):
        ask_pdf_question("Python is a programming language.", "   ")


def test_valid_question():
    pdf_text = """
    Python is a programming language.
    It is widely used for web development and automation.
    """

    answer = ask_pdf_question(
        pdf_text,
        "What is Python?"
    )

    assert isinstance(answer, str)
    assert len(answer.strip()) > 0
