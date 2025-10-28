from google import genai
from dotenv import load_dotenv
import os


class Generation:
    
    def __init__(self, model="gemini-2.5-flash"):
        # 1. Carrega a chave da API
        load_dotenv()
        # 2. Inicializa o cliente UMA VEZ
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = model 
     
    def generate(self, prompt):
        
        # REMOVIDA A LINHA: client = genai.Client() (Usamos self.client)

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        ) 

        return response.text 