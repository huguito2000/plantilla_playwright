import os
import random

import logging
from playwright.sync_api import Locator
from src.utils.helpers import BrowserManager


class BasePage:

    def __init__(self, ambiente="qa", browser_type: str = "chromium", headless: bool = False,
                 http_credentials: dict = None):
        """
        Función de utilidad para abrir el navegador y obtener la página.

        Args:
            browser_type (str): El tipo de navegador a iniciar ('chromium', 'firefox', 'webkit'). Por defecto 'chromium'.
            headless (bool): Si se debe ejecutar el navegador en modo headless.
            http_credentials (dict): Diccionario con 'username' y 'password' para Basic Auth.

        Returns:
            Page: Objeto Page de Playwright para interactuar con el sitio web.
            :param ambiente: Ambiente donde se haran las pruebas.
        """

        self.manager = BrowserManager(ambiente, browser_type=browser_type, headless=headless,
                                      http_credentials=http_credentials)
        self.page = self.manager.page

    def navigate(self, url: str):
        """Navega a una URL específica."""
        logging.info("Se navega a la url seleccionada")
        return self.page.goto(url)

    def open_browser_base(self, url: str):
        logging.info("se abre el explorador")
        self.navigate(url)
        return self.page

    def take_screenshot(self, name: str):
        """Toma una captura de pantalla y la guarda en la carpeta de reportes."""
        # Se asegura de que la carpeta de reportes existe antes de guardar
        if not os.path.exists("tmp/screenshots"):
            os.makedirs("tmp/screenshots")
        self.page.screenshot(path=f"tmp/screenshots/{name}.png")

    def scroll_to_element(self, selector: str):
        """Hace scroll hasta que el elemento especificado sea visible."""
        # Localiza el elemento y realiza el scroll into view
        self.page.locator(selector).scroll_into_view_if_needed()

    def scroll(self, direction: str, amount: int = 500):
        """
        Realiza scroll en la página según la dirección y cantidad especificada.
        Direcciones permitidas: 'up', 'down', 'left', 'right'.
        """
        # Ejecuta JavaScript en la página para realizar el scroll
        if direction.lower() == 'down':
            self.page.mouse.wheel(0, amount)
        elif direction.lower() == 'up':
            self.page.mouse.wheel(0, -amount)
        elif direction.lower() == 'right':
            self.page.mouse.wheel(amount, 0)
        elif direction.lower() == 'left':
            self.page.mouse.wheel(-amount, 0)
        else:
            raise ValueError(f"Dirección de scroll no válida: {direction}")

    def select_random_option(
            self,
            container_selector: str | Locator = "div.dropdown-select",
            option_selector: str = "span",
            trigger: str | Locator | None = None
    ) -> str | None:
        """
        Selecciona un elemento de manera aleatoria dentro de un combo box o dropdown.

        :param container_selector: Selector CSS/XPath o Locator del contenedor de opciones.
        :param option_selector: Selector CSS/XPath para identificar los elementos de las opciones (por defecto 'span').
        :param trigger: Selector o Locator opcional sobre el cual hacer clic para desplegar las opciones.
        :return: El texto de la opción seleccionada o None si no hay opciones disponibles.
        """
        if trigger:
            trigger_loc = self.page.locator(trigger) if isinstance(trigger, str) else trigger
            trigger_loc.click()

        container = self.page.locator(container_selector) if isinstance(container_selector, str) else container_selector
        container.wait_for(state="visible")

        options = container.locator(option_selector)
        options.first.wait_for(state="visible")

        count = options.count()
        if count > 0:
            index = random.randint(0, count - 1)
            selected_option = options.nth(index)
            selected_text = selected_option.inner_text()
            selected_option.click()
            logging.info(f"Se selecciono el elemento {selected_text}")
            return selected_text
        else:
            logging.info("No se encontraron opciones en el combo box")
            return None
