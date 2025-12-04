import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext, messagebox
import threading
import sys
import json
import time

# --- TUS IMPORTS ORIGINALES ---
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select 
from docx import Document

# Asumo que estos archivos existen en tu carpeta
try:
    from word import Word
    from consultas import Consultas
except ImportError:
    print("ADVERTENCIA: No se encontraron los módulos 'word' o 'consultas'. Asegúrate de que están en la carpeta.")

# --- CLASE PRINCIPAL DE LA INTERFAZ ---
class AutomationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Automatización GPS Interactivo")
        self.root.geometry("700x600")
        self.root.config(bg="#f0f0f0")

        # Variables de control
        self.archivo_word = tk.StringVar()
        self.licencia = tk.StringVar(value="DEV-000000-0000")
        self.materia_target = tk.StringVar(value="Sharing 5 - - - BC")
        self.unidad_target = tk.StringVar(value="Unidad 1")
        
        # Variables lógicas globales de tu script
        self.titulo_juego = ""
        self.conteo_de_preguntas = 0
        self.inst = ""
        self.preguntas = []
        self.driver = None

        self._crear_ui()

    def _crear_ui(self):
        # Frame Principal
        main_frame = tk.Frame(self.root, bg="#f0f0f0", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 1. Sección de Configuración
        tk.Label(main_frame, text="Configuración", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor="w")
        
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID, padx=10, pady=10)
        form_frame.pack(fill=tk.X, pady=5)

        # Licencia
        tk.Label(form_frame, text="Licencia Usuario:", bg="white").grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.licencia, width=30).grid(row=0, column=1, sticky="w", padx=10)

        # Materia
        tk.Label(form_frame, text="Nombre Materia (Exacto):", bg="white").grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.materia_target, width=30).grid(row=1, column=1, sticky="w", padx=10)

        # Unidad
        tk.Label(form_frame, text="Unidad:", bg="white").grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(form_frame, textvariable=self.unidad_target, width=30).grid(row=2, column=1, sticky="w", padx=10)

        # Selección de Archivo
        tk.Label(form_frame, text="Archivo Word:", bg="white").grid(row=3, column=0, sticky="w", pady=5)
        file_frame = tk.Frame(form_frame, bg="white")
        file_frame.grid(row=3, column=1, sticky="w", padx=10)
        
        tk.Entry(file_frame, textvariable=self.archivo_word, width=20, state="readonly").pack(side=tk.LEFT)
        tk.Button(file_frame, text="Buscar...", command=self.seleccionar_archivo, bg="#ddd").pack(side=tk.LEFT, padx=5)

        # 2. Botones de Acción
        btn_frame = tk.Frame(main_frame, bg="#f0f0f0", pady=15)
        btn_frame.pack(fill=tk.X)

        self.btn_iniciar = tk.Button(btn_frame, text="INICIAR AUTOMATIZACIÓN", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), height=2, command=self.iniciar_hilo)
        self.btn_iniciar.pack(fill=tk.X)

        # 3. Consola de Salida
        tk.Label(main_frame, text="Progreso / Logs:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(anchor="w", pady=(10, 0))
        self.console = scrolledtext.ScrolledText(main_frame, height=15, state="disabled", font=("Consolas", 9))
        self.console.pack(fill=tk.BOTH, expand=True)

    def log(self, mensaje):
        """Escribe en la consola de la UI"""
        self.console.config(state="normal")
        self.console.insert(tk.END, mensaje + "\n")
        self.console.see(tk.END)
        self.console.config(state="disabled")
        self.root.update_idletasks() # Forzar actualización visual

    def seleccionar_archivo(self):
        filename = filedialog.askopenfilename(filetypes=[("Word Documents", "*.docx")])
        if filename:
            self.archivo_word.set(filename)

    def iniciar_hilo(self):
        if not self.archivo_word.get():
            messagebox.showerror("Error", "Debes seleccionar un archivo Word primero.")
            return
        
        # Desactivar botón para evitar doble clic
        self.btn_iniciar.config(state="disabled", text="Ejecutando... Por favor espere")
        
        # Ejecutar en un hilo separado para no congelar la GUI
        thread = threading.Thread(target=self.ejecutar_logica)
        thread.start()

    # --- AQUÍ VA TU LÓGICA ADAPTADA ---
    def ejecutar_logica(self):
        try:
            self.log("=== Iniciando Procesamiento AI ===")
            
            # 1. Procesamiento Word / AI
            w = Word(Document(self.archivo_word.get()))
            res = w.Trabajar_con_word()
            
            con = Consultas()
            self.inst = con.Crea_Instrucciones()

            self.log("Consultando a Gemini/AI...")
            json_juego = w.trabajar_con_AI(res)
            self.log(f"Respuesta AI recibida (Longitud: {len(json_juego)})")
            
            self.leer_json(json_juego)
            self.log(f"Título del juego: {self.titulo_juego}")

            # 2. Automatización Selenium
            self.log("=== Iniciando Navegador Web ===")
            self.driver = webdriver.Chrome()
            self.driver.maximize_window()
            
            url_web = "https://gpsinteractivo.com/login"
            self.driver.get(url_web)
            
            # Login
            try:
                self.log("Intentando Login...")
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/div[1]/div/input'))).send_keys(self.licencia.get())
                boton_inicio = self.driver.find_element(By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/button')
                boton_inicio.click()
                self.log("Login enviado.")
            except Exception as e:
                self.log(f"Error en Login: {e}")

            time.sleep(5)
            self.agregar_contenido_selenium()
            
            self.log("=== PROCESO TERMINADO CON ÉXITO ===")
            messagebox.showinfo("Éxito", "La automatización finalizó correctamente.")

        except Exception as e:
            self.log(f"ERROR FATAL: {str(e)}")
            messagebox.showerror("Error", f"Ocurrió un error: {e}")
        finally:
            self.btn_iniciar.config(state="normal", text="INICIAR AUTOMATIZACIÓN")

    def leer_json(self, json_a_leer):
        try:
            data = json.loads(json_a_leer)
            self.log("JSON decodificado correctamente.")
            self.titulo_juego = data["cuestionario"]
            self.conteo_de_preguntas = len(data["preguntas"])
            self.log(f"Total de preguntas: {self.conteo_de_preguntas}")
            self.preguntas = []
            for pregunta in data["preguntas"]:
                self.preguntas.append(pregunta)
        except json.JSONDecodeError as e:
            self.log(f"Error al decodificar JSON: {e}")

    def agregar_contenido_selenium(self):
        driver = self.driver
        self.log("Navegando a agregar contenido...")
        
        # Botón Agregar Contenido
        WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.XPATH, '/html/body/app-root/app-administrador/section/div/section[2]/div[1]/div/div[2]/button[1]'))).click()
        time.sleep(5)
        
        # Selector Materia
        select_materia = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[1]/select')
        materia = Select(select_materia)
        
        # Usamos la variable de la interfaz
        materia_deseada = self.materia_target.get()
        try:
            materia.select_by_visible_text(materia_deseada)
            self.log(f"Materia seleccionada: {materia_deseada}")
        except:
            self.log(f"Error: No se encontró la materia '{materia_deseada}'. Seleccionando la primera opción por defecto.")
        
        time.sleep(2)

        # Selector Multimedia
        select_multimedia = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[2]/div[1]/select')
        multimedia = Select(select_multimedia)
        multimedia.select_by_visible_text('Juegos')

        # Selector Unidad
        select_unidad = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[1]/select')
        unidad = Select(select_unidad)
        unidad_deseada = self.unidad_target.get()
        try:
            unidad.select_by_visible_text(unidad_deseada)
        except:
             self.log(f"No se encontró '{unidad_deseada}', intenta verificar el nombre.")
        
        time.sleep(2)

        # Idioma
        select_idioma = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[2]/select')
        idioma = Select(select_idioma)
        idioma.select_by_visible_text('All')
        time.sleep(2)

        # Título
        driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[1]/div[1]/div[1]/input').send_keys(self.titulo_juego)
        time.sleep(2)

        # Tipo Juego
        select_tipo_juego = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[1]/select')
        tipo_juego = Select(select_tipo_juego)
        tipo_juego.select_by_visible_text('Opción Múltiple')
        time.sleep(2)

        # Descripción e Instrucciones
        driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[2]/input').send_keys("Progresión 1")
        driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div/div[2]/div[3]/input').send_keys(self.inst)
        time.sleep(2)

        # Loop de preguntas
        self.log("Insertando preguntas...")
        for i, pregunta_contenido in enumerate(self.preguntas, start=1):
            lista_opciones = []
            for j, opcion in enumerate(pregunta_contenido["opciones"], start=1):
                lista_opciones.append(opcion)
            
            self.log(f"Insertando P{i}: {pregunta_contenido['enunciado'][:30]}...")
            
            pregunta_input = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div[1]/input')
            pregunta_input.send_keys(pregunta_contenido["enunciado"])
            time.sleep(2)
            
            contador = 0
            for numero in range(2, 6):
                boton_agregar_respuesta = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div['+str(numero)+']/button')
                boton_agregar_respuesta.click()
                time.sleep(0.5)               
                driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[2]/div['+str(numero)+']/div/div/div/input').send_keys(lista_opciones[contador])
                contador += 1
            
            boton_nueva_pregunta = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/app-addjuegos/div[2]/div[1]/button')
            boton_nueva_pregunta.click()
            time.sleep(0.5)

# --- PUNTO DE ENTRADA ---
if __name__ == "__main__":
    root = tk.Tk()
    app = AutomationApp(root)
    root.mainloop()