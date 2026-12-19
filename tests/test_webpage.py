
import pytest

from research_assistant.webpage import validate_url


def test_valid_http_url():
    assert validate_url("http://example.com") == "http://example.com"


def test_valid_https_url():
    assert validate_url("https://example.com") == "https://example.com"


def test_empty_url():
    with pytest.raises(ValueError):
        validate_url("")


def test_invalid_url():
    with pytest.raises(ValueError):
        validate_url("hello.com")


def test_unsupported_protocol():
    with pytest.raises(ValueError):
        validate_url("ftp://example.com")


def test_missing_hostname():
    with pytest.raises(ValueError):
        validate_url("https://")
