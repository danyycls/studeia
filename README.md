# StudyIA

Assistente de estudos com IA para gerar questões objetivas de concursos públicos brasileiros usando LangChain e Ollama.

Versão em inglês: [README.en.md](/home/danyele/Documents/projects/studyia/README.en.md)

## Visão Geral

O projeto gera uma questão de múltipla escolha com:

- enunciado
- 4 alternativas: `A`, `B`, `C`, `D`
- alternativa correta
- explicação didática

A saída é validada com Pydantic e retornada em JSON.

## Tecnologias

- Python
- LangChain
- Ollama
- Pydantic

## Estrutura do Projeto

```text
studyia/
├── agent/
├── config/
├── prompts/
├── schemas/
├── services/
├── tools/
├── main.py
├── requirements.txt
├── README.md
└── README.en.md
```

## Guia de Arquitetura

### `agent/`

Contém a orquestração principal do fluxo da aplicação.

- `study_agent.py`: executa o fluxo controlado do agente e chama a tool responsável por gerar o item de estudo.

### `config/`

Contém as configurações centrais da aplicação.

- `settings.py`: carrega as variáveis de ambiente a partir do `.env`.
- `logging.py`: configura o padrão de logs da aplicação.

### `prompts/`

Contém os prompts usados para instruir o modelo.

- `study_prompt.py`: define o prompt base e monta o texto enviado ao modelo.

### `schemas/`

Contém os contratos de entrada e saída com validação.

- `study_item_schema.py`: define os schemas Pydantic para o request e para a resposta estruturada da questão.

### `services/`

Contém a integração com o modelo de linguagem.

- `llm_service.py`: implementa o serviço genérico de geração de texto usando o modelo configurado no `.env`.

### `tools/`

Contém a tool registrada pelo agente.

- `generate_study_item.py`: recebe `topic`, `level` e `exam_style`, chama o modelo, registra logs e valida o JSON retornado.

### Arquivos de raiz

- `main.py`: ponto de entrada da aplicação.
- `requirements.txt`: dependências do projeto.
- `README.md`: documentação em português.
- `README.en.md`: documentação em inglês.

## Requisitos

- Python 3.12+
- Ollama instalado localmente
- Um modelo disponível no Ollama, como `llama3`

## Instalação

1. Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Inicie o Ollama em outro terminal:

```bash
ollama serve
```

4. Baixe o modelo configurado:

```bash
ollama pull llama3
```

## Variáveis de Ambiente

Crie um arquivo `.env` com base no `.env.example`.

Exemplo:

```env
LLM_MODEL=llama3
LLM_TEMPERATURE=0.2
LLM_BASE_URL=http://localhost:11434
LLM_TIMEOUT_SECONDS=180
LOG_LEVEL=INFO
```

## Como Executar

Execute:

```bash
python main.py
```

## Exemplo de Saída

```json
{
  "question": "Qual é a finalidade do princípio da legalidade na administração pública?",
  "options": {
    "A": "Permitir que agentes públicos ajam livremente quando não houver lei",
    "B": "Exigir que a administração pública atue de acordo com a lei",
    "C": "Priorizar decisões políticas acima das normas jurídicas",
    "D": "Eliminar a discricionariedade administrativa em todos os casos"
  },
  "correct_answer": "B",
  "explanation": "O princípio da legalidade exige que a administração pública atue conforme a lei. Os agentes públicos só podem fazer o que o ordenamento jurídico permite."
}
```

## Logs

O projeto usa o módulo nativo `logging` do Python.

Você pode controlar o nível de log no `.env`:

```env
LOG_LEVEL=INFO
```

## Observações

- O modelo utilizado é definido por `LLM_MODEL`
- As configurações são carregadas centralmente por `config/settings.py`
- No momento, a implementação suporta apenas Ollama
- Se você alterar o `.env`, reinicie a aplicação para recarregar as configurações
- Pastas `__pycache__` são geradas automaticamente pelo Python
- Arquivos `__init__.py` indicam que os diretórios são pacotes Python
