from dotenv import load_dotenv
load_dotenv()

import os
import openai

# Recupera configurações das variáveis de ambiente
BASE_URL = os.getenv("LLM_BASE_URL")
API_KEY = os.getenv("LLM_API_KEY")
MODEL_NAME = os.getenv("LLM_MODEL")

# Validação das variáveis obrigatórias
if not BASE_URL:
    raise ValueError("Variável de ambiente LLM_BASE_URL não foi configurada.")

if not API_KEY:
    raise ValueError("Variável de ambiente LLM_API_KEY não foi configurada.")

if not MODEL_NAME:
    raise ValueError("Variável de ambiente LLM_MODEL não foi configurada.")

client = openai.OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300
)

print("=== CHAT COM A LLM DEVEL ===")
print("Digite 'sair' para encerrar.\n")

while True:

    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    resposta = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": pergunta
            }
        ]
    )

    print("\nLLM:", resposta.choices[0].message.content)
    print()