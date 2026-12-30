import pytest

from airpipe.config import ConfigError, get_openaq_api_key


def test_returns_the_key(monkeypatch):
    monkeypatch.setenv("OPENAQ_API_KEY", "clave-de-prueba")
    assert get_openaq_api_key() == "clave-de-prueba"


@pytest.mark.parametrize("value", ["", "   "])
def test_fails_if_key_is_blank(monkeypatch, value):
    monkeypatch.setenv("OPENAQ_API_KEY", value)
    with pytest.raises(ConfigError):
        get_openaq_api_key()


def test_fails_if_key_is_missing(monkeypatch):
    monkeypatch.delenv("OPENAQ_API_KEY", raising=False)
    with pytest.raises(ConfigError):
        get_openaq_api_key()
