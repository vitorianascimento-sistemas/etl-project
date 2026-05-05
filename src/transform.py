import os
import pandas as pd
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_ai_news(user: pd.Series) -> str:
    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=f"Você é um especialista em marketing bancário. Crie uma mensagem para {user['nome']} sobre a importância dos investimentos (máximo de 100 caracteres)"
    )
    
    print(response.text.strip())

    return response.text.strip()

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df['mensagem'] = df.apply(generate_ai_news, axis=1)
    return df