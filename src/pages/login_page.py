from src.pages.base_page import BasePage
from src.locators.login_locators import LoginLocators

class LoginPage(BasePage):
    """Page Object para la funcionalidad de Login."""

    def login(self, username, password):
        """Realiza el proceso de login con las credenciales dadas."""
        # Ingresa el nombre de usuario
        self.page.fill(LoginLocators.USERNAME_INPUT, username)
        # Ingresa la contraseña
        self.page.fill(LoginLocators.PASSWORD_INPUT, password)
        # Hace clic en el botón de iniciar sesión
        self.page.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Obtiene el texto del mensaje de error si aparece."""
        # Recupera el contenido de texto del mensaje de error
        return self.page.inner_text(LoginLocators.ERROR_MESSAGE)
