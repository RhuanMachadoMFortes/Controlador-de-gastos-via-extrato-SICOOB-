import os
from dotenv import load_dotenv
from google import genai

# Carrega as variaveis do ficheiro .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chave GEMINI_API_KEY não encontrada no ficheiro .env")

# Inicializa o cliente da API do Gemini
client = genai.Client(api_key=api_key)

# Envia um pedido simples de teste
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Responde apenas com: Ligação ao Gemini efetuada com sucesso!"
)

print(response.text)