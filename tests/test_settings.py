from escai.settings import Settings


def test_settings_accept_groq_key_and_current_model_aliases(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-secret")
    monkeypatch.setenv("GROQ_MODEL", "openai/gpt-oss-120b")
    monkeypatch.setenv("ESCAI_API_TOKEN", "test-api-token")
    settings = Settings(_env_file=None)
    assert settings.groq_api_key is not None
    assert settings.groq_api_key.get_secret_value() == "test-secret"
    assert settings.groq_model == "openai/gpt-oss-120b"
    assert settings.api_token is not None
    assert settings.api_token.get_secret_value() == "test-api-token"


def test_settings_allow_explicit_template_directory_and_reject_bad_device():
    import pytest

    settings = Settings(_env_file=None, templates_dir="custom/templates")
    assert str(settings.templates_dir) == "custom/templates"

    with pytest.raises(ValueError):
        Settings(_env_file=None, device="tpu")

    with pytest.raises(ValueError):
        Settings(_env_file=None, mmr_lambda=1.5)
