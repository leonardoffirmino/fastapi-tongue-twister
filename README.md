# FastAPI Orchestrator + Integration Streamlit (Tongue Twister)

Projeto desenvolvido para aprendizado sobre como hospedar uma LLM via Ollama (`tinyllama`) utilizando um serviço em FastAPI e fornecendo uma interface para o usuário em Streamlit gerar tongue twister.

Os tongue twisters são os famosos trava-línguas. Como estou em uma jornada de aprendizado de inglês, surgiu a ideia de unir esse objetivo pessoal ao desenvolvimento deste projeto.

**Visão Geral**
- **Backend (orquestrador)**: serviço FastAPI que recebe prompts, enriquece com um prompt especialista e chama o Ollama via HTTP. Ponto de entrada: [fastapi-orchestrator/run.py](fastapi-orchestrator/run.py).
- **Driver Ollama (backend)**: cliente HTTP assíncrono que se conecta à API do Ollama em `http://localhost:11434` e usa o modelo `tinyllama`: [fastapi-orchestrator/src/drivers/ollama_client.py](fastapi-orchestrator/src/drivers/ollama_client.py).
- **Frontend (Streamlit)**: aplicação Streamlit que envia prompts ao orquestrador e exibe mensagens em formato de chat: [integration-python/main.py](integration-python/main.py) e view em [integration-python/src/views/chat_view.py](integration-python/src/views/chat_view.py).
- **Driver de integração (cliente Streamlit)**: envia requests JSON ao endpoint do orquestrador (`/generate`): [integration-python/src/drivers/ollama_driver.py](integration-python/src/drivers/ollama_driver.py).

**Estrutura de pastas (resumo)**
- [fastapi-orchestrator](fastapi-orchestrator)
  - `run.py` — inicializa o servidor Uvicorn/FastAPI
  - `src/main/routes.py` — rota `/generate` que enriquece prompt e chama o cliente Ollama
  - `src/drivers/ollama_client.py` — cliente assíncrono que consome a API do Ollama
  - `src/prompts/prompt_programmer.py` — template de prompt especialista (usado para gerar tongue twisters)

- [integration-python](integration-python)
  - `main.py` — app Streamlit (página `Tongue twister`)
  - `prompt.txt` — instruções / prompt template usado para desenvolvimento
  - `src/drivers/ollama_driver.py` — envia o prompt para o orquestrador FastAPI
  - `src/views/chat_view.py` — componentes visuais do Streamlit

Pré-requisitos
- Python 3.10+ (ou equivalente)
- Ollama instalado e acessível localmente (API HTTP)
- Rede entre o Streamlit e o orquestrador (localhost por padrão)

Instalação rápida
1. Criar e ativar virtualenv

```
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate      # Windows (PowerShell)
```

2. Instalar dependências (exemplo mínimo)

```
pip install fastapi uvicorn httpx requests streamlit
```

Configurar e iniciar Ollama
- Instale o Ollama seguindo as instruções oficiais: https://ollama.com/
- Baixe / prepare o modelo `tinyllama` (nome usado no cliente):

```
ollama pull tinyllama
```

- Garanta que a API HTTP do Ollama esteja acessível (por padrão `http://localhost:11434`). O cliente do backend usa `http://localhost:11434` e envia para o endpoint `/api/chat`.

Rodando o orquestrador (FastAPI)
- A partir da pasta raíz do repositório, execute:

```
python fastapi-orchestrator/run.py
```

- O servidor iniciará em `http://0.0.0.0:3001` (conforme `run.py`). A rota usada pelo frontend é `POST /generate` e recebe JSON:

```
{
  "user_prompt": "Seu prompt aqui"
}
```

Exemplo de chamada direta (curl)

```
curl -X POST http://localhost:3001/generate \
  -H "Content-Type: application/json" \
  -d '{"user_prompt": "Gere um tongue twister em Português sobre gatos"}'
```

Rodando o front-end (Streamlit)

```
streamlit run integration-python/main.py --server.port 8501
```

- Abra `http://localhost:8501` no navegador. A interface exibe campo de texto, histórico de mensagens e botão de enviar.

Como os componentes se comunicam
- O Streamlit (`integration-python`) usa `OllamaDriver` para enviar o prompt do usuário ao orquestrador FastAPI em `http://localhost:3001/generate`.
- O orquestrador pega o `user_prompt`, aplica o template especialista definido em `src/prompts/prompt_programmer.py` e chama o cliente `OllamaClient` que envia o prompt para a API do Ollama (`/api/chat`) pedindo resposta do modelo `tinyllama`.

Variáveis e endpoints configuráveis
- `fastapi-orchestrator/src/drivers/ollama_client.py`: parâmetro `base_url` (padrão `http://localhost:11434`) — altere se sua instância Ollama expor a API em outro host/porta.
- `integration-python/src/drivers/ollama_driver.py`: parâmetro `base_url` (padrão `http://localhost:3001`) — altere se o orquestrador rodar em outra porta.

Boas práticas e sugestões
- Para desenvolvimento local, execute Ollama e o FastAPI no mesmo host (localhost) para reduzir latência.
- Se desejar streaming de resposta: habilite `stream=True` nas requisições ao Ollama e adapte o endpoint e frontend para consumir eventos de stream.
- Trate e logue erros no orquestrador para facilitar depuração de chamadas à LLM.

Customizando os tongue twisters
- Edite o template `TONGUE_TWISTER_EXPERT_PROMPT` em [fastapi-orchestrator/src/prompts/prompt_programmer.py](fastapi-orchestrator/src/prompts/prompt_programmer.py) para ajustar estilo, tom, nível de dificuldade e idioma.

Desenvolvimento e testes
- Teste o backend isoladamente com `curl` ou `httpie` apontando para `http://localhost:3001/generate`.
- Teste o frontend iniciando o Streamlit e verificando logs no console para erros de conexão com o orquestrador.

