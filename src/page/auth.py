from src.data.catalogs import Catalogs
from src.page.BasePage import BasePage


class Auth(BasePage):
    """Se crea la clase authenticacion"""
    def __init__(self):
        #Se puede agregar el ambiente, explorador y si se quiere ver el navegador en los parentecis del contructor suoer
        super().__init__(ambiente="qa")
        self.catalogs = Catalogs()
        self.env = self.catalogs.env
        self.url = self.env["URL"]

        self.open_browser_base(self.url)




