# AccountingAgent

Assistente contábil construído ao longo do curso **Engenharia de Agentes de IA em Produção** (I2A2 Brasil, Série IA para Experts, turma piloto).

Autor: Felipe Leme Correa da Silva

## O que é

Ao fim do curso, o AccountingAgent vai:

1. **Receber** documentos fiscais e extrair as informações
2. **Interpretar** a natureza da operação, consultando conhecimento contábil e fiscal
3. **Propor** classificação e lançamentos, com evidências e justificativa
4. **Validar** as próprias decisões e informar o nível de confiança
5. **Pedir aprovação humana** e registrar tudo para auditoria
6. **Operar** exposto por uma API, em container

O projeto cresce a cada ciclo do curso.

| Versão | Ciclo | Situação |
|---|---|---|
| 0.1 | Aula 1: estrutura e primeira chamada ao LLM | ✅ |
| 0.2 | Aula 2: agent loop com estado, condição de término e tratamento de erro | ✅ |
| 0.4 | Desafio 1: planejamento e execução com ferramentas | em andamento (entrega até 05/01/2027) |

## Tecnologias

- Python 3.10+
- [LangChain](https://python.langchain.com/) como framework de agentes
- Claude (Anthropic) como LLM, via `langchain-anthropic`
- pytest para testes

## Estrutura

```text
accounting-agent/
├── pyproject.toml          # dependências e metadados
├── .env.example            # modelo das variáveis de ambiente
├── src/accounting_agent/
│   ├── config.py           # lê o .env
│   ├── llm/client.py       # cria o LLM (ponto único)
│   ├── agents/             # agentes (a partir da Aula 2)
│   ├── tools/              # ferramentas que o agente pode chamar
│   ├── skills/
│   ├── primeira_chamada.py # Aula 1
│   └── experimentos.py     # Aula 1: limites do LLM sozinho
├── notebooks/
│   ├── 01_primeira_chamada.ipynb        # Aula 1 passo a passo (Colab ou VS Code)
│   ├── 02_1_prompts_para_agentes.ipynb  # Aula 2: prompts (Colab)
│   ├── 02_2_agent_loop.ipynb            # Aula 2: demonstração do loop (Colab)
│   └── 02_3_accounting_agent_0_2.ipynb  # Aula 2: exercício, AccountingAgent 0.2 (Colab)
├── tests/
└── docs/
    ├── experimentos.md     # registro dos experimentos da Aula 1
    └── evidencias/         # saídas reais das execuções
```

## Como executar

Exemplos para PowerShell no Windows.

**1. Criar e ativar o ambiente virtual**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear o script de ativação, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e abra o terminal de novo.

**2. Instalar**

```powershell
pip install -e ".[dev]"
```

**3. Configurar a chave**

```powershell
Copy-Item .env.example .env
```

Abra o `.env` e cole sua chave da Anthropic (gerada em console.anthropic.com). O `.env` está no `.gitignore` e nunca vai para o GitHub.

**4. Rodar**

```powershell
python -m accounting_agent.primeira_chamada   # primeira chamada ao LLM
python -m accounting_agent.experimentos       # os três experimentos da Aula 1
pytest                                        # testes (não chamam a API)
```

### Notebook no Google Colab

1. Em colab.research.google.com: **Arquivo → Fazer upload de notebook** e escolha `notebooks/01_primeira_chamada.ipynb`.
2. Clique no ícone 🔑 (Secrets), crie `ANTHROPIC_API_KEY` com a sua chave e ligue **Acesso ao notebook**.
3. Rode as células em ordem com **Shift+Enter**.

## Princípios

- Não usar um agente quando uma função determinística resolve o problema
- Segredos fora do código
- Toda saída do LLM que vira lançamento contábil é validada por código
- Usar só dados fictícios nos experimentos

## Licença

[MIT](LICENSE)
