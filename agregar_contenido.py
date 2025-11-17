import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select 
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import time
import sys
import json

from docx import Document

from google import genai
from api_key_google import API_GOOGLE as kg

from word import Word
from consultas import Consultas

url_web = "https://gpsinteractivo.com/login"
licencia_usuario = "DEV-000000-0000"
json_juego = "texto de prueba"

#Datos sobre  el JSON
titulo_juego = ""
conteo_de_preguntas = 0

#Obtener instrucciones desde la IA
inst = ""
preguntas = []

def agregar_contenido(driver):

    print("Navegando a la sección de agregar contenido...")
    boton_agregar_contenido = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/section/div/section[2]/div[1]/div/div[2]/button[1]')
    boton_agregar_contenido.click()
    time.sleep(5)  # Esperar a que la página cargue completamente
   
    select_materia= driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[1]/select')
    materia = Select(select_materia)
    opciones_materias = materia.options
    print("Materias disponibles:")
    for opcion in opciones_materias:
        print(f" - {opcion.text}")
    materia.select_by_visible_text('Sharing 5 - - - BC')
    time.sleep(2)


    select_multimedia = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[2]/div[1]/select')
    multimedia = Select(select_multimedia)
    multimedia.select_by_visible_text('Juegos')

    select_unidad = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[1]/select')
    unidad = Select(select_unidad)
    unidad.select_by_visible_text('Unidad 1')
    for u in unidad.options:
        print(f" - {u.text}")
    time.sleep(2)

    select_idioma = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[2]/select')
    idioma = Select(select_idioma)
    idioma.select_by_visible_text('All')
    for i in idioma.options:
        print(f" - {i.text}")
    time.sleep(2)

    titulo = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[1]/div[1]/div[1]/input').send_keys(titulo_juego)
    time.sleep(2)

    select_tipo_juego = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[1]/select')
    tipo_juego = Select(select_tipo_juego)
    tipo_juego.select_by_visible_text('Opción Múltiple')
    for i in tipo_juego.options:
        print(f" - {i.text}")
    time.sleep(2)

    descripcion = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[2]/input').send_keys("Progresión 1")
    time.sleep(2)

    instrucciones = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[3]/input').send_keys(inst)
    time.sleep(2)

    #pregunta_input = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div[1]/input')
    #time.sleep(2)

    for i, pregunta_contenido in enumerate(preguntas, start=1 ):
        lista_opciones = []
        for j, opcion in enumerate (pregunta_contenido["opciones"], start=1):
            lista_opciones.append(opcion)
            print(f"   {j}. {opcion}")
        print(pregunta_contenido["enunciado"])
        print(str(preguntas.count))
        pregunta_input = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div[1]/input').send_keys(pregunta_contenido["enunciado"])
        time.sleep(2)
        contador = 0
        for numero in range(2, 6):
                print(numero)
                boton_agregar_respuesta = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div['+str(numero)+']/button')
                boton_agregar_respuesta.click()
                time.sleep(0.5)                
                respuesta_input_text = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div['+str(numero)+']/div/div/div/input').send_keys(lista_opciones[contador])
                contador = contador +1
        boton_nueva_pregunta = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[1]/button')
        boton_nueva_pregunta.click()
        time.sleep(0.5)

    
def leer_json(json_a_leer):
    try:
        data = json.loads(json_a_leer)
        print("JSON cargado correctamente:", data["cuestionario"])
        global titulo_juego
        titulo_juego = data["cuestionario"]
        global conteo_de_preguntas
        conteo_de_preguntas = len(data["preguntas"])
        print("total de preguntas = "+ str(conteo_de_preguntas))
        global preguntas
        for pregunta in data["preguntas"]:
            preguntas.append(pregunta)
            print(pregunta)


    except json.JSONDecodeError as e:
        print("Error al decodificar JSON:", e)

if __name__ == "__main__":

    #AI
    w = Word(Document("Juego2.docx"))
    res = w.Trabajar_con_word()
    
    con = Consultas()
    inst = con.Crea_Instrucciones()

    json_juego = w.trabajar_con_AI(res)
    print (json_juego)    
    leer_json(json_juego)
    print(titulo_juego)
    
    #Automatización
    print ("Iniciando el navegador...")
    driver = webdriver.Chrome()
    driver.get(url_web)
    driver.maximize_window()
    driver.find_element(By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/div[1]/div/input').send_keys(licencia_usuario)
    
    boton_inicio = driver.find_element(By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/button')
    boton_inicio.click()  

    time.sleep(5)  # Esperar a que la página cargue completamente
    agregar_contenido(driver)    
    time.sleep(100000)