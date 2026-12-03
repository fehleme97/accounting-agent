import pytest

from accounting_agent import config


def test_sem_chave_da_erro_claro(monkeypatch):
    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", None)
    with pytest.raises(RuntimeError, match="ANTHROPIC_API_KEY"):
        config.exigir_chave()


def test_chave_de_exemplo_nao_vale(monkeypatch):
    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", "sua_chave_aqui")
    with pytest.raises(RuntimeError):
        config.exigir_chave()


def test_get_llm_usa_modelo_do_env(monkeypatch):
    from accounting_agent.llm import client

    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", "chave-de-teste")
    monkeypatch.setattr(config, "LLM_MODEL", "claude-haiku-5-5")
    assert client.get_llm().model == "claude-haiku-5-5"
