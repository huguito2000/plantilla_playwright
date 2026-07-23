import logging
import os
import random
import plotly.offline as pyo
import plotly.graph_objs as go

import datetime
from datetime import datetime
from plotly.subplots import make_subplots
from src.data.data_service import DataService

class Catalogs:
    """
    Clase para la gestión de catálogos de datos y configuración de rutas.
    """

    def __init__(self):
        self.env = {
            "URL": os.getenv("URL"),
            "RESOURCES_DIR": os.getenv("RESOURCES_DIR"),
            "HTTP_USER": os.getenv("HTTP_USER"),
            "HTTP_PASS": os.getenv("HTTP_PASS"),
        }

        self.data_service = DataService()


    @staticmethod
    def create_logs():
        # Crear el directorio de logs si no existe
        log_dir = os.path.join(os.getcwd(), 'tmp', 'logs')
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # Generar un nombre de archivo con marca de tiempo
        log_filename = datetime.now().strftime('log_%Y-%m-%d_%H-%M-%S.log')
        log_filepath = os.path.join(log_dir, log_filename)

        # Configurar el logger raíz
        root_logger = logging.getLogger()
        root_logger.setLevel(logging.INFO)

        # Limpiar manejadores existentes para evitar duplicados si se llama varias veces
        if root_logger.hasHandlers():
            root_logger.handlers.clear()

        # Formato de los logs
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

        # Manejador para archivo
        file_handler = logging.FileHandler(log_filepath, encoding='utf-8')
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)

        # Manejador para consola
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        root_logger.addHandler(console_handler)

        logging.info(f"✅ Sistema de logs iniciado. Archivo: {log_filepath}")

    def get_route(self):
        """Obtiene la ruta base del proyecto."""
        print("se obtiene la ruta 📍")
        self.route = os.getcwd()

        return self.route

    def multimedia_files(self, file):
        """Obtiene rutas aleatorias para archivos multimedia (img/video)."""
        print("se obtiene archivo multimedia 📂")
        route_img = self.get_route()

        if file == "img":
            photos = random.randint(0, 11)
            route = (route_img + '/resources/' + file + '/' + str(photos) + '.jpeg')
            return route
        elif file == "video":
            photos = random.randint(1, 8)
            route = (route_img + '/resources/' + file + '/' + str(photos) + '.mp4')
            return route
        else:
            return "error de ruta"

    def up_pdfs(self):
        """Obtiene una ruta aleatoria para archivos PDF."""
        print("se obtiene un PDF 📄")
        base = self.get_route()
        pdf = ['alberto', 'carlos', 'cristian', 'daniel', 'diana', 'mario', 'octavio', 'romero']
        aleatorio = random.choice(pdf)
        ruta_pdf = (base + '/resources/pdf/' + str(aleatorio) + '.pdf')
        print("la ruta es " + ruta_pdf)
        return ruta_pdf

    def data_user(self):
        """Obtiene datos aleatorios de usuario."""
        return self.data_service.data_user()

    def get_random_tel(self, pospago=False):
        #Se obtiene un numero de telefono aleatoriamente desde la lista del archivo .env
        if pospago:
            lista_dn = self.dn_pospago.split(",") if self.dn_pospago else []
            if lista_dn:
                numero_tel_pos = random.choice(lista_dn)
                print(f"El número pospago seleccionado aleatoriamente es: {numero_tel_pos}")
                return numero_tel_pos
            else:
                print("La lista pospago está vacía o la variable DN no existe.")
                return None
        else:
            lista_dn = self.dn_prepago.split(",") if self.dn_prepago else []
            if lista_dn:
                numero_tel_pre = random.choice(lista_dn)
                print(f"El número prepago seleccionado aleatoriamente es: {numero_tel_pre}")
                return numero_tel_pre
            else:
                print("La lista de prepago está vacía o la variable DN no existe.")
                return None

    def get_password(self, name, last_name, second_last_name, birth_date):
        """Genera una contraseña basada en los datos del usuario."""
        return self.data_service.get_password(name, last_name, second_last_name, birth_date)

    def success_stories(self, results, function_results):
        print("Calculando los casos de exito... 💻")
        try:
            casos = len(results)
            exito = sum(results)
            fallo = casos - exito
            print('pasaron:', exito)
            print('fallaron:', fallo)
            total = {"exito": exito, "fallo": fallo}

            if exito == casos:
                status_message = 'Pasaron las pruebas 👍🏻\n'
                print(status_message)
                return True, total, function_results
            else:
                status_message = 'No pasaron las pruebas ☠️\n'
                print(status_message)
                return False, total, function_results

        except Exception as e:
            print("No se hizo el calculo 😭", e)

    def reporthtml(self, resultados, total, colores_estado={"exito": "#198754", "fallo": "#DC3545"}):
        """
        Genera y abre un reporte HTML interactivo con los resultados de la ejecución del demo.

        Args:
            resultados (list): Una lista de tuplas, donde cada tupla contiene (nombre_accion, estado).
                               El estado es 1 para éxito y 0 para fallo.
            total (dict): Un diccionario con el conteo de {"exito": int, "fallo": int}.
            colores_estado (dict, optional): Diccionario para personalizar los colores de éxito y fallo.
        """
        # Procesar datos para los gráficos
        acciones_x = [accion for accion, _ in resultados]
        acciones_y = [1 for _ in resultados]
        estados = [estado for _, estado in resultados]
        colores_barras = [colores_estado["exito"] if estado == 1 else colores_estado["fallo"] for estado in estados]

        # Calcular totales
        total_acciones = len(resultados)
        total_exito = total["exito"]
        total_fallo = total["fallo"]

        # Crear la figura con subplots
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=("Detalle de Acciones Ejecutadas", "Resumen de Resultados"),
            specs=[[{"type": "bar"}], [{"type": "domain"}]],
            row_heights=[0.7, 0.3],
            vertical_spacing=0.15
        )

        # 1. Gráfico de Barras
        fig.add_trace(
            go.Bar(
                x=acciones_x,
                y=acciones_y,
                name="Acciones",
                marker=dict(color=colores_barras),
                text=["Éxito" if estado == 1 else "Fallo" for estado in estados],
                textposition="inside",
                textfont=dict(color="white")
            ),
            row=1, col=1
        )

        # 2. Gráfico de Pastel
        fig.add_trace(
            go.Pie(
                labels=["✅ Éxitos", "❌ Fallos"],
                values=[total_exito, total_fallo],
                name="Resultados",
                marker_colors=[colores_estado["exito"], colores_estado["fallo"]]
            ),
            row=2, col=1
        )

        # Personalizar el Layout General
        fig.update_layout(
            height=1000,
            title_text="📊 Reporte de Automatización - Demo Bait",
            title_x=0.5,
            showlegend=False,
            xaxis_tickangle=-45,  # Mejora la legibilidad de las etiquetas
            annotations=[
                dict(
                    text=f"Total de acciones: {total_acciones}",
                    x=0.5, y=1.08, xref="paper", yref="paper",
                    showarrow=False, font=dict(size=16)
                ),
            ]
        )

        # Ocultar el eje Y de la gráfica de barras ya que no aporta valor
        fig.update_yaxes(title_text="", showticklabels=False, row=1, col=1)

        # Generar nombre de archivo dinámico y exportar
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"reports/reporte_bait_{timestamp}.html"

        print(f"✅ Reporte generado exitosamente en: {nombre_archivo}")
        pyo.plot(fig, filename=nombre_archivo, auto_open=True)


