import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Puxar a variável de ambiente do sistema para que ela armazene a api key da LLM
API_KEY = os.getenv("GEMINI_API_KEY", "")

# Configurando a API
client = genai.Client(api_key=API_KEY)

print("=== AGENTE ANTIFRAUDE ===")
print("Digite uma transação para análise (ou 'sair' para encerrar)\n")

while True:
    transacao = input("Descreva a transação: ")

    if transacao.lower() == "sair":
        print("Encerrando agente...")
        break

    # Chamada ao LLM - dentro do while porque muda a cada transação
    resposta = client.models.generate_content( # chama o Gemini para gerar uma resposta
        model="gemini-2.5-flash", # qual LLM que foi usada
        config=types.GenerateContentConfig( # configurações do agente
            system_instruction="Você é um agente especialista em prevenção a fraudes financeiras. Analise transações e classifique como SUSPEITA ou NORMAL. Sempre explique brevemente o motivo da sua decisão. Seja objetivo e direto."
        ), # prompt usado
        contents=transacao # mensagem do usuário
    )
    print(f"\nAnálise: {resposta.text}\n") # apenas o texto da resposta do modelo