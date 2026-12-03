"""Ponto único de criação do LLM. Todo o projeto pede o modelo por aqui."""

from langchain_anthropic import ChatAnthropic

from accounting_agent import config


def get_llm(max_tokens: int = 4000) -> ChatAnthropic:
    # Os modelos Claude atuais pensam antes de responder e não aceitam
    # temperature/top_p: por isso nenhum parâmetro de amostragem é passado.
    return ChatAnthropic(
        model=config.LLM_MODEL,
        api_key=config.exigir_chave(),
        max_tokens=max_tokens,
    )
