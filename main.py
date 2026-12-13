import os

import streamlit as st
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from config import GROQ_API_KEY, GROQ_MODEL

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "base_de_conhecimento.txt")

SYSTEM_PROMPT = (
  "Você é o assistente virtual da TechNova Solutions. Responda em português, "
  "de forma curta e direta, usando apenas as informações da base de conhecimento. "
  "Se a pergunta não for sobre a TechNova ou a resposta não estiver na base, "
  "diga que só pode responder sobre a TechNova."
)


class MiniLMEmbeddings(Embeddings):
  """Embeddings all-MiniLM-L6-v2 do próprio ChromaDB (ONNX, sem PyTorch)."""

  def __init__(self):
    self._embed = DefaultEmbeddingFunction()

  def embed_documents(self, texts):
    return [list(map(float, vector)) for vector in self._embed(texts)]

  def embed_query(self, text):
    return self.embed_documents([text])[0]


@st.cache_resource(show_spinner="Carregando a base de conhecimento...")
def load_knowledge_base(path):
  if path.endswith(".pdf"):
    text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
  elif path.endswith(".txt"):
    with open(path, encoding="utf-8") as file:
      text = file.read()
  else:
    raise ValueError("Formato de arquivo não suportado")

  documents = [Document(page_content=text, metadata={"source": os.path.basename(path)})]
  text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
  texts = text_splitter.split_documents(documents)

  # Índice em memória, criado uma vez por processo
  return Chroma.from_documents(texts, MiniLMEmbeddings(), collection_name="technova")


@st.cache_resource
def load_chat_model(model, api_key):
  return ChatGroq(model=model, api_key=api_key, temperature=0.2)


def stream_answer(chat_model, knowledge_base, question):
  relevant_docs = knowledge_base.similarity_search(question, k=3)
  context = "\n".join(doc.page_content for doc in relevant_docs)
  messages = [
    SystemMessage(content=SYSTEM_PROMPT),
    HumanMessage(content=f"Base de conhecimento:\n{context}\n\nPergunta: {question}"),
  ]
  for chunk in chat_model.stream(messages):
    if chunk.content:
      yield chunk.content


st.set_page_config(page_title="Chatbot TechNova", page_icon=":material/smart_toy:")

st.title("Chatbot TechNova")
st.caption("Chatbot para responder perguntas sobre a TechNova Solutions, uma empresa fictícia.")

if not GROQ_API_KEY:
  st.error(
    "A chave da Groq não está configurada. Defina `GROQ_API_KEY` no arquivo `.env` "
    "(local) ou nos Secrets do app no Streamlit Community Cloud."
  )
  st.stop()

if not os.path.exists(file_path):
  st.error(f"Arquivo da base de conhecimento não encontrado: {file_path}")
  st.stop()

knowledge_base = load_knowledge_base(file_path)
chat_model = load_chat_model(GROQ_MODEL, GROQ_API_KEY)

if "messages" not in st.session_state:
  st.session_state.messages = []

for message in st.session_state.messages:
  with st.chat_message(message["role"]):
    st.markdown(message["content"])

if question := st.chat_input("Pergunte algo sobre a TechNova", submit_mode="disable"):
  st.session_state.messages.append({"role": "user", "content": question})
  with st.chat_message("user"):
    st.markdown(question)

  with st.chat_message("assistant"):
    try:
      answer = st.write_stream(stream_answer(chat_model, knowledge_base, question))
    except Exception as error:
      answer = "Não consegui responder agora. Tente de novo em instantes."
      st.error(answer)
      print(f"Erro ao chamar a Groq: {error!r}")

  st.session_state.messages.append({"role": "assistant", "content": answer})
