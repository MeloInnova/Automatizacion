from google import genai
from api_key_google import API_GOOGLE as kg

class Consultas:
    client = genai.Client(api_key=kg)

    def __init__(self):
        pass

    def Crea_Instrucciones(self):
        response = self.client.models.generate_content(
            model="gemini-2.5-flash", 
            contents="Crea instrucciones para un cuestionario de 4 posibles respuestas. solo 50 caracteres a lo mucho. No agregues texto adicional, solo la instrucción."
        )
        return response.text
