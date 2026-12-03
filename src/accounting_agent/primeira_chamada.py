"""Aula 1: primeira chamada a um LLM com LangChain.

Executar:  python -m accounting_agent.primeira_chamada
"""

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent.llm import get_llm

prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um contador."),
    ("human", "Classifique: {descricao}"),
])


def main() -> None:
    # O "|" monta uma cadeia: o prompt é preenchido e o resultado vai para o LLM.
    chain = prompt | get_llm()
    resposta = chain.invoke({"descricao": "papel e toner, R$ 480"})
    print(resposta.text)


if __name__ == "__main__":
    main()
