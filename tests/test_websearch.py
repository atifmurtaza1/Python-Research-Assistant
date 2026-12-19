
import pytest

from research_assistant.websearch import search_web


def test_empty_search_query():
    with pytest.raises(ValueError):
        search_web("")


def test_whitespace_search_query():
    with pytest.raises(ValueError):
        search_web("   ")


def test_invalid_max_results():
    with pytest.raises(ValueError):
        search_web("Python", max_results=0)


def test_max_results_above_limit():
    with pytest.raises(ValueError):
        search_web("Python", max_results=21)


def test_valid_search():
    results = search_web("Python programming language", max_results=3)

    assert isinstance(results, list)
    assert len(results) <= 3
