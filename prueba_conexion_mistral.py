import os
from mistralai import Mistral
import api_key_mistral as key_mistral

api_key = key_mistral.KEY
model = "mistral-large-latest"

client = Mistral(api_key=api_key)

chat_response = client.chat.complete(
    model = model,
    messages = [
        {
            "role": "user", 
            "content": "Analiza el siguiente texto y dime: cuantos cuestionarios existen, cuantas preguntas, respuestas hay en total, y cual es tu pregunta favorita con sus respectivas respuestas. Al final genera un JSON considerando el texto. El JSON solo deberá llevar números y letras, en caso de que tenga otros simbolos convertirlos a numeros y letras. El texto es el siguiente: \n\n" +
            "(x-h)^2 + (y-k)^2 = r^2 Altura máxima alcanzada Calcular áreas sombreadas exactas Circunferencia Definir solo una línea recta Ecuación cúbica El exterior de un círculo El exterior de una circunferencia El interior de una parábola El ángulo y el radio Elipse Encontrar raíces de funciones Es una circunferencia Es una elipse Es una parábola Es una región sombreada Función cuadrática Función lineal Iguales Inicio del movimiento Instrucción: Lee cada enunciado o pregunta y selecciona la opción correcta. La distancia entre focos La longitud del eje menor La línea tangente a una curva La pendiente La trayectoria de un proyectil Línea recta Mínimo 15 preguntas con 4 opciones de respuesta. Nombre de juego: Puntos geométricos Opción múltiple Paralelas Parábola Perpendiculares Pregunta 10: ¿Qué representa la inecuación x + y ≤ 10 en el plano? Pregunta 11: ¿Qué forma tiene la gráfica de una función cuadrática en el plano cartesiano? Pregunta 12: ¿Cuál es el significado geométrico de la ecuación (x−h)²+(y−k)²=r²? Pregunta 13: En una elipse, el eje mayor es el segmento: Pregunta 14: La condición para que dos rectas sean perpendiculares es: Pregunta 15: ¿Qué representa gráficamente la inecuación (x−2)²+(y+1)²≥9? Pregunta 1: ¿Qué conjunto de puntos define una circunferencia? Pregunta 2: El lugar geométrico de los puntos cuya distancia a un foco y a una directriz es igual es: Pregunta 3: Una elipse con eje vertical más largo tiene como ecuación: Pregunta 4: Las inecuaciones con dos incógnitas permiten: Pregunta 5: Una trayectoria de proyectil se modela con: Pregunta 6: x^2 + y^2 ≤ 225 representa: Pregunta 7: ¿Qué indica el vértice de una parábola que modela un proyectil? Pregunta 8: La condición m₁·m₂ = -1 indica que dos rectas son: Pregunta 9: El área del sector circular depende de: Puntos a diferentes alturas Puntos con pendiente constante Puntos equidistantes de un centro Puntos que forman una recta Que determina la pendiente Que está siempre en el eje x Que pasa por los dos focos Que une cualquier punto con el centro Recta Representar regiones del plano Sistema lineal Tangentes Tiempo de vuelo Un triángulo Una parábola Una parábola invertida Una recta que corta en (5,5) Una región circular Una región debajo de la recta Una zona de cobertura circular Velocidad inicial m₁ + m₂ = 0 m₁ = m₂ m₁ − m₂ = 90 m₁·m₂ = −1 x^2 + y^2 = 1 x^2/4 + y^2/9 = 1 x^2/9 + y^2/4 = 1"
        },
    ]
)

print(chat_response.choices[0].message.content)
