
import pytest

from research_assistant.summarizer import summarize_text


def test_empty_text():
    with pytest.raises(ValueError):
        summarize_text("")


def test_whitespace_text():
    with pytest.raises(ValueError):
        summarize_text("   ")


def test_valid_summarization():
    text = """
    Python is a popular programming language.
    It is used in web development, automation,
    data science, and artificial intelligence.
    """

    summary = summarize_text(text)

    assert isinstance(summary, str)
    assert len(summary.strip()) > 0
