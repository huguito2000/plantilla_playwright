import logging

from src.locators.locators_auth import LocatorsAuth as la
from src.data.catalogs import Catalogs
from src.page.BasePage import BasePage


class Auth(BasePage):
    """Se crea la clase authenticacion"""
    def __init__(self):
        #Se puede agregar el ambiente, explorador y si se quiere ver el navegador en los parentecis del contructor suoer
        super().__init__(ambiente="qa", http_credentials=False)
        self.catalogs = Catalogs()
        self.catalogs.create_logs()
        self.env = self.catalogs.env
        self.url = self.env["URL"]

        self.page = self.open_browser_base(self.url)

        #locators login
        self.email = self.page.locator(la.EMAIL)



    def step_login(self):
        logging.info("Se inicia el login")
        #Se hace una espera para que la pagina cargue completamente
        self.page.wait_for_load_state("networkidle")
        logging.info("Carga de la pagina completada exitosamente")
        self.email.fill("huguito.love@yopmail.com")





