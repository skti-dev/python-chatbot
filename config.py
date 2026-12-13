import os

from dotenv import load_dotenv

load_dotenv()

# Modelo da Groq. O llama3-8b-8192 e o llama-3.1-8b-instant foram descontinuados;
# troque pela variável GROQ_MODEL se este também sair do ar.
DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_setting(name, default=None):
  """Lê uma configuração do ambiente (.env) ou dos Secrets do Streamlit."""
  value = os.getenv(name)
  if value:
    return value
  try:
    import streamlit as st

    if name in st.secrets:
      return st.secrets[name]
  except Exception:
    # Sem secrets.toml (rodando localmente só com .env)
    pass
  return default


GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_MODEL = get_setting("GROQ_MODEL", DEFAULT_MODEL)
