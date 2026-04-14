
from playwright.sync_api import Page, Response

class BasePage:


    def __init__(self, page: Page):
        """
        Inicializa la clase base con una instancia de la página de Playwright.
        """
        self.page = page

    def navigate(self, url: str) -> Response | None:
        """Navega a una URL específica."""
        return self.page.goto(url)

    def wait_for_selector(self, selector: str, timeout: float = 30000):
        """Espera a que un selector esté presente en el DOM."""
        return self.page.wait_for_selector(selector, timeout=timeout)

    def click(self, selector: str):
        """Realiza un clic en el elemento especificado."""
        self.page.click(selector)

    def fill(self, selector: str, value: str):
        """Escribe texto en un campo de entrada."""
        self.page.fill(selector, value)

    def is_visible(self, selector: str) -> bool:
        """Verifica si un elemento es visible."""
        return self.page.is_visible(selector)

    def get_text(self, selector: str) -> str:
        """Obtiene el texto contenido en un elemento."""
        return self.page.inner_text(selector)

    def take_screenshot(self, name: str):
        """Toma una captura de pantalla y la guarda en la carpeta de reportes."""
        # Se asegura de que la carpeta de reportes existe antes de guardar
        import os
        if not os.path.exists("reports/screenshots"):
            os.makedirs("reports/screenshots")
        self.page.screenshot(path=f"reports/screenshots/{name}.png")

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