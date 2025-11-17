from docx import Document
from google import genai
from api_key_google import API_GOOGLE as kg

# Cargar el documento
ruta_word = Document("Juego2.docx")

json_estructura = """{
  "cuestionario": "Nombre del cuestionario",
  "preguntas": [
    {
      "numero": 1,
      "enunciado": "Texto de la pregunta",
      "opciones": [
        "Opción 1",
        "Opción 2",
        "Opción 3",
        "Opción 4"
      ],
      "respuesta_correcta": 1
    }
  ]
}"""


# Usamos un set para evitar repeticiones
valores = set()

class Word: 
    def __init__(self, ruta_word):
        self.ruta_word = ruta_word

    def Trabajar_con_word(self): 
        resultado = ""

        # Recorrer todas las tablas del documento
        for table in ruta_word.tables:
            for row in table.rows:
                # Extraer texto de cada celda y agregar al set
                for cell in row.cells:
                    texto = cell.text.strip()
                    if texto:  # evitar cadenas vacías
                        valores.add(texto)

        # Convertimos a lista, la ordenamos y luego a string
        valores_ordenados = sorted(valores)
        resultado = " ".join(valores_ordenados)

        print(resultado)
        return resultado
    
    def trabajar_con_AI(self,texto):
        client = genai.Client(api_key=kg)
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents="crea una estructura json del siguiente cuentionario, la estructura es la siguiente:" 
            + json_estructura + 
            " y este es el cuestionario:" + 
            texto + ". Para formatear el texto, debes quitar simbolos raros, y si es de matemáticas, si ves potencias y subindices, trátalos como números enteros normales, si ves simbolos de mayor o igual o menor o igual trátalo como 2 simbolos, como <= ó >= según sea el caso. Quita símbolos especiales como los simbolos de potencia.  "
            "IMPORTANTE: no agregues texto antes ni después, "
            "solo entrega el JSON puro."
        )
        resultado = response.text.strip()

        if resultado.startswith("```"):
            resultado = resultado.strip("`")

            resultado = resultado.replace("json", "", 1).strip()

        import re
        match = re.search(r'\{[\s\S]*\}', resultado)
        if match:
            resultado = match.group(0)

        print("JSON limpio detectado:\n", resultado[:300], "...\n")
        return resultado