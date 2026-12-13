# Chatbot Technova

Chatbot em Streamlit que responde perguntas sobre a TechNova Solutions, uma empresa fictícia, usando RAG sobre uma base de conhecimento em texto.

[![Demo](https://img.shields.io/badge/demo-streamlit-2ea44f)](https://skti-dev-python-chatbot.streamlit.app/)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776ab?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-ff4b4b?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1c3c3c?logo=langchain)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)

![Conversa com o chatbot sobre a TechNova, incluindo a recusa de uma pergunta fora do tema](docs/images/conversa.png)

**[Abrir a demo](https://skti-dev-python-chatbot.streamlit.app/)** · [Ver outros projetos no hub](https://skti-dev.github.io/portfolio-vue-3/)

## Sobre

Exemplo de RAG para quem quer montar um bot sobre os próprios documentos: troque o arquivo de texto e adapte. A demo é usada pelo navegador, sem conta; para rodar localmente é preciso uma chave da [Groq](https://console.groq.com/).

| Facilidade de uso | Status |
|---|---|
| Abre e usa | Funcional |

## Funcionalidades

- Chat em Streamlit (`st.chat_message`) com resposta em streaming e o histórico da conversa na sessão.
- Base de conhecimento lida de `base_de_conhecimento.txt` (o código também aceita `.pdf`).
- Texto dividido em trechos de 1000 caracteres (sobreposição de 100) e indexado em memória no ChromaDB com embeddings `all-MiniLM-L6-v2` (versão ONNX do próprio Chroma, sem PyTorch). O índice é criado uma vez por processo.
- Os 3 trechos mais similares à pergunta vão como contexto para o modelo na Groq (`openai/gpt-oss-20b` por padrão).
- Sem a chave configurada, o app mostra um aviso em vez de quebrar.

## Imagens

| Tela inicial |
|---|
| ![Tela inicial com o campo de pergunta](docs/images/chat.png) |

## Como usar

### Online

Abra **https://skti-dev-python-chatbot.streamlit.app/**, digite uma pergunta sobre a TechNova e aperte Enter. Se aparecer a tela de app adormecido, clique para acordá-lo.

### Rodar localmente

Requisitos: Python 3.12, pip e uma chave da API da [Groq](https://console.groq.com/).

```bash
git clone https://github.com/skti-dev/python-chatbot.git
cd python-chatbot
python -m venv venv
source venv/bin/activate   # no Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # preencha a GROQ_API_KEY
streamlit run main.py
```

Abra http://localhost:8501.

| Comando | O que faz |
|---|---|
| `streamlit run main.py` | Inicia o chat |

## Configuração

| Variável | Obrigatória | Para que serve |
|---|---|---|
| `GROQ_API_KEY` | Sim | Chave da API da Groq usada pelo modelo |
| `GROQ_MODEL` | Não | Modelo da Groq (padrão `openai/gpt-oss-20b`) |

```bash
cp .env.example .env
```

As variáveis podem vir do `.env` (local) ou dos Secrets do app no Streamlit Community Cloud (Manage app → Settings → Secrets, no formato `GROQ_API_KEY = "..."`). Se o modelo padrão for descontinuado, defina `GROQ_MODEL` com um [modelo disponível](https://console.groq.com/docs/models).

Para usar outra base, edite `base_de_conhecimento.txt`; para um PDF, aponte `file_path` em `main.py` para o arquivo.

## Stack

- Python 3.12
- [Streamlit](https://streamlit.io/)
- [LangChain](https://www.langchain.com/) e ChromaDB
- Embeddings `all-MiniLM-L6-v2` (ONNX, via ChromaDB)
- Modelo de linguagem via [Groq](https://groq.com/)

## Estrutura

```
├── main.py                    # app Streamlit e lógica do RAG
├── config.py                  # lê GROQ_API_KEY e GROQ_MODEL do .env ou dos Secrets
├── base_de_conhecimento.txt   # informações da empresa fictícia
├── requirements.txt
└── .devcontainer/             # ambiente Python 3.12 para Codespaces
```

## Créditos e avisos

- A TechNova Solutions, seus funcionários e produtos são fictícios.
- Modelo de linguagem servido pela [Groq](https://groq.com/); embeddings do modelo [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

## Licença

Código sob a licença MIT. Veja [`LICENSE`](LICENSE).

---

Feito por [Augusto Seabra](https://github.com/skti-dev) · parte do [hub de projetos](https://skti-dev.github.io/portfolio-vue-3/)
