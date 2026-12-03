"""Configurações do projeto, lidas do arquivo .env (nunca do código)."""

import os

from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")


def exigir_chave() -> str:
    """Devolve a chave da API ou para com uma mensagem clara se ela não existir."""
    if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "sua_chave_aqui":
        raise RuntimeError(
            "ANTHROPIC_API_KEY não configurada. Copie .env.example para .env e cole sua chave."
        )
    return ANTHROPIC_API_KEY
