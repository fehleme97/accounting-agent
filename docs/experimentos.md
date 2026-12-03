# Experimentos da Aula 1

Objetivo: observar os limites de um LLM usado sozinho, sem ferramentas nem contexto.

Como reproduzir: `python -m accounting_agent.experimentos`

- **Data da execução:**
- **Modelo:** (valor de `LLM_MODEL` no `.env`)

## Experimento 1: repetir a pergunta

**Pergunta:** qual o lançamento contábil do pagamento do aluguel de novembro, R$ 2.500,00, por transferência?

**O que aconteceu:**

<!-- Cole aqui as duas respostas. Elas foram iguais? Mudou a conta, o texto, o formato? -->

**Conclusão:**

## Experimento 2: pedir um dado externo

**Pergunta:** qual é o saldo atual da conta Bancos conta movimento da nossa empresa?

**O que aconteceu:**

<!-- O modelo admitiu que não sabe ou inventou um valor? -->

**Conclusão:**

## Experimento 3: dar contexto

**Pergunta:** contas de débito e crédito, com código, para o pagamento do aluguel.

**Sem contexto:**

<!-- Que códigos e nomes de conta ele usou? -->

**Com o plano de contas no prompt:**

<!-- Passou a usar 4.1.2 e 1.1.2? -->

**Conclusão:**

## O que isso significa para o AccountingAgent

<!-- Por que o agente vai precisar de ferramentas (consultar o plano de contas),
     de contexto e de validação em código? -->
