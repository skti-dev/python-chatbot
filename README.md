# Chatbot Technova

![Tela do chatbot](https://github.com/user-attachments/assets/1c574a48-2961-4a82-a2fb-1dd28845ca28)
![Exemplo de conversa](https://github.com/user-attachments/assets/864841d0-d8cf-4155-9c13-a98ba5312c40)

Chatbot em Streamlit que responde perguntas sobre a TechNova Solutions (empresa fictícia) usando RAG: os trechos mais relevantes de uma base de conhecimento são recuperados com LangChain + ChromaDB e enviados ao modelo da Groq.

**Demo:** [skti-dev-python-chatbot.streamlit.app](https://skti-dev-python-chatbot.streamlit.app/)

## Funcionalidades

- Interface de chat em Streamlit com histórico da conversa na sessão.
- Base de conhecimento carregada de `base_de_conhecimento.txt` (o código também aceita arquivos `.pdf`).
- Texto dividido em trechos de 1000 caracteres (sobreposição de 100) e indexado com embeddings `sentence-transformers/all-MiniLM-L6-v2` no ChromaDB (`chroma_db/`).
- Busca dos 3 trechos mais similares à pergunta, usados como contexto para o modelo `llama3-8b-8192` via Groq.

## Estrutura do Projeto

```
python-chatbot/
├── .devcontainer/devcontainer.json
├── chroma_db/                  # banco vetorial persistido pelo Chroma
├── base_de_conhecimento.txt
├── config.py
├── main.py
└── requirements.txt
```

- `base_de_conhecimento.txt`: texto com as informações da empresa fictícia.
- `config.py`: carrega as variáveis de ambiente (via `python-dotenv`) e valida a `GROQ_API_KEY`.
- `main.py`: aplicação Streamlit com a lógica do chatbot.
- `requirements.txt`: dependências do projeto.

## Requisitos

- Python 3.11 (versão usada no devcontainer do projeto)
- pip
- Uma chave de API da [Groq](https://console.groq.com/)

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/skti-dev/python-chatbot.git
cd python-chatbot
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate   # No Windows: venv\Scripts\activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Copie o arquivo de exemplo e preencha sua chave:

```bash
cp .env.example .env
```

## Uso

1. Execute o aplicativo Streamlit:

```bash
streamlit run main.py
```

2. Acesse `http://localhost:8501` no navegador para conversar com o chatbot.

## Variáveis de Ambiente

| Variável       | Obrigatória | Descrição                                   |
| -------------- | ----------- | ------------------------------------------- |
| `GROQ_API_KEY` | Sim         | Chave da API da Groq usada pelo modelo LLM. |

## Personalização

- Para alterar a base de conhecimento, edite `base_de_conhecimento.txt`. Para usar um PDF, ajuste o caminho `file_path` em `main.py` para apontar para o arquivo `.pdf`.

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

> Desenvolvido por _Augusto Seabra_
