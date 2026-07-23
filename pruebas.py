import time

from src.page.auth import Auth

if __name__ == '__main__':

    # Este es un objeto de la clase autentificación
    prueba = Auth()
    prueba.step_login()
    time.sleep(20)