import os
import google.generativeai as genai
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env (onde está sua chave da API)
load_dotenv()  

# Pega a chave da API do arquivo .env
CHAVE_API_KEY = os.getenv("GEMINI_API_KEY")

# Configura o Gemini com a chave da API
genai.configure(api_key=CHAVE_API_KEY)

# Define qual modelo do Gemini você vai usar
MODELO_ESCOLHIDO = "gemini-1.5-flash"

# Instrução do "sistema" → define a personalidade/comportamento do assistente
prompt_sistema = "Vc é um assistente virtual rapido e eficiente. Responda apenas com as informações solicitadas."

# Cria uma instância do modelo com a instrução do sistema
llm = genai.GenerativeModel(
    model_name=MODELO_ESCOLHIDO,
    system_instruction=prompt_sistema
)

# Função que recebe uma mensagem (msg) e retorna a resposta do Gemini
def ia(msg: str) -> str:
    try:
        # Chama o modelo passando a mensagem do usuário
        resposta = llm.generate_content(msg)

        # Retorna apenas o texto da resposta
        return resposta.text
    
    except Exception as e:
        # Caso dê erro (ex: chave inválida, problema de rede), retorna mensagem amigável
        return f"Desculpe, ocorreu um erro ao processar sua solicitação: {(e)}"

