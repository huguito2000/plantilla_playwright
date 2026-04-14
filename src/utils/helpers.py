from playwright.sync_api import sync_playwright, Page

import logging
import os
from dotenv import load_dotenv


class BrowserManager:
    """
    Gestiona el ciclo de vida del navegador Playwright (inicialización y cierre).
    """

    def __init__(self, headless: bool = False, slow_mo: int = 500):
        logging.info("Iniciando Playwright y lanzando el navegador")
        self._playwright = sync_playwright().start()
        self.browser = self._playwright.chromium.launch(headless=headless, slow_mo=slow_mo)
        # Forzar el locale a inglés y zona horaria genérica para que OrangeHRM siempre esté en el mismo formato
        self.context = self.browser.new_context(locale="en-US", timezone_id="America/New_York")
        self.page = self.context.new_page()

    def close(self):
        """
        Cierra el navegador y detiene la instancia de Playwright.
        """
        logging.info("Cerrando el navegador")
        self.browser.close()
        self._playwright.stop()


def setup_browser(headless: bool = False) -> tuple[Page, BrowserManager]:
    """
    Función de utilidad para abrir el navegador y obtener la página.

    Returns:
        tuple: (objeto Page de Playwright, instancia de BrowserManager)
    """
    manager = BrowserManager(headless=headless)
    return manager.page, manager


def enviroment_test(ambiente="qa"):

    environment = os.getenv('ENVIRONMENT', ambiente)
    dotenv_path = os.path.join('etc', f'.env.dev.{environment}')

    # Load the base .env.dev file first, then the environment-specific one
    load_dotenv(os.path.join('etc', '.env.dev'))
    load_dotenv(dotenv_path)