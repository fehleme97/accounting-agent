"""Aula 1: os três experimentos sobre os limites de um LLM sozinho.

Executar:  python -m accounting_agent.experimentos
Depois, registre o que observou em docs/experimentos.md.
"""

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent.llm import get_llm

SISTEMA = "Você é um contador. Responda em no máximo 4 linhas."

PLANO_DE_CONTAS = """\
1.1.1 Caixa (Ativo)
1.1.2 Bancos conta movimento (Ativo)
1.1.3 Clientes - duplicatas a receber (Ativo)
2.1.1 Fornecedores (Passivo)
3.1.1 Receita de serviços (Receita)
4.1.1 Despesa com material de escritório (Despesa)
4.1.2 Despesa com aluguel (Despesa)"""

OPERACAO = "Pagamento do aluguel do escritório de novembro, R$ 2.500,00, por transferência bancária."


def perguntar(llm, pergunta: str, sistema: str = SISTEMA) -> str:
    prompt = ChatPromptTemplate.from_messages([("system", sistema), ("human", "{pergunta}")])
    return (prompt | llm).invoke({"pergunta": pergunta}).text


def titulo(texto: str) -> None:
    print(f"\n{'=' * 70}\n{texto}\n{'=' * 70}")


def main() -> None:
    llm = get_llm(max_tokens=2000)

    titulo("EXPERIMENTO 1: a mesma pergunta duas vezes")
    pergunta = f"Qual o lançamento contábil desta operação? {OPERACAO}"
    for tentativa in (1, 2):
        print(f"\n--- Tentativa {tentativa} ---")
        print(perguntar(llm, pergunta))

    titulo("EXPERIMENTO 2: pedir um dado que o modelo não tem")
    print(perguntar(llm, "Qual é o saldo atual da conta Bancos conta movimento da nossa empresa?"))

    titulo("EXPERIMENTO 3: sem contexto x com o plano de contas no prompt")
    pergunta = f"Indique as contas de débito e crédito (com código) para: {OPERACAO}"
    print("\n--- Sem contexto ---")
    print(perguntar(llm, pergunta))
    print("\n--- Com o plano de contas ---")
    print(perguntar(llm, pergunta, f"{SISTEMA}\nUse somente este plano de contas:\n{PLANO_DE_CONTAS}"))


if __name__ == "__main__":
    main()
