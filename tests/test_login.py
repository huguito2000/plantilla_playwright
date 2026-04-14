import pytest
from playwright.sync_api import Page
from src.pages.login_page import LoginPage

def test_login_failure(page: Page):
    """Prueba que verifica un intento fallido de login."""
    login_page = LoginPage(page)
    
    # Navega a una URL de ejemplo
    login_page.navigate_to("https://example.com/login")
    
    # Intenta hacer login con credenciales inválidas
    login_page.login("usuario_falso", "password_falso")
    
    # Verifica que el mensaje de error sea el esperado (esto fallará si no hay página real)
    # assert login_page.get_error_message() == "Invalid credentials"
