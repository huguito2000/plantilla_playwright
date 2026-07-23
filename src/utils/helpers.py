import logging
import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, Page

from src.data.catalogs import Catalogs


class MultiWrapper:
    """
    Un envoltorio que replica las operaciones sobre múltiples objetos de Playwright
    (por ejemplo, múltiples páginas, navegadores o contextos) de forma simultánea.
    """

    def __init__(self, targets):
        self._targets = list(targets)

    def __getattr__(self, name):
        # Obtener el atributo del primer objetivo para determinar su comportamiento
        first_target = self._targets[0]
        attr = getattr(first_target, name)

        if callable(attr):
            def wrapper(*args, **kwargs):
                results = []
                for t in self._targets:
                    # Resolver argumentos que puedan ser también MultiWrapper
                    resolved_args = []
                    for arg in args:
                        if isinstance(arg, MultiWrapper):
                            idx = self._targets.index(t)
                            resolved_args.append(arg._targets[idx])
                        else:
                            resolved_args.append(arg)

                    resolved_kwargs = {}
                    for k, v in kwargs.items():
                        if isinstance(v, MultiWrapper):
                            idx = self._targets.index(t)
                            resolved_kwargs[k] = v._targets[idx]
                        else:
                            resolved_kwargs[k] = v

                    # Modificación especial para capturas de pantalla para evitar sobrescritura
                    if name == "screenshot":
                        browser_name = None
                        if hasattr(t, "context") and hasattr(t.context, "browser") and t.context.browser:
                            browser_name = t.context.browser.browser_type.name
                        elif hasattr(t, "browser") and t.browser:
                            browser_name = t.browser.browser_type.name
                        elif hasattr(t, "browser_type"):
                            browser_name = t.browser_type.name

                        if browser_name:
                            if "path" in resolved_kwargs:
                                original_path = resolved_kwargs["path"]
                                base, ext = os.path.splitext(original_path)
                                resolved_kwargs["path"] = f"{base}_{browser_name}{ext}"
                            elif len(resolved_args) > 0 and isinstance(resolved_args[0], str):
                                original_path = resolved_args[0]
                                base, ext = os.path.splitext(original_path)
                                resolved_args[0] = f"{base}_{browser_name}{ext}"

                    res = getattr(t, name)(*resolved_args, **resolved_kwargs)
                    results.append(res)

                # Procesar resultados
                if not results:
                    return None
                first_res = results[0]
                if first_res is None:
                    return None
                if isinstance(first_res, (str, int, float, bool, bytes)):
                    return first_res
                if isinstance(first_res, list):
                    wrapped_list = []
                    min_len = min(len(r) for r in results)
                    for i in range(min_len):
                        wrapped_list.append(MultiWrapper([r[i] for r in results]))
                    return wrapped_list
                if isinstance(first_res, dict):
                    return first_res
                return MultiWrapper(results)

            return wrapper
        else:
            # Propiedad o atributo simple
            if attr is None or isinstance(attr, (str, int, float, bool, bytes, dict, list)):
                return attr
            prop_values = [getattr(t, name) for t in self._targets]
            return MultiWrapper(prop_values)

    def __repr__(self):
        return f"MultiWrapper({self._targets})"


class BrowserManager:
    """
    Gestiona el ciclo de vida del navegador Playwright (inicialización y cierre).
    """

    def __init__(self, ambiente="qa", browser_type: str = "chromium", headless: bool = False, slow_mo: int = 500,
                 credentials: bool= False):
        http_credentials = None
        if credentials:
            http_credentials = get_http_credentials(ambiente)

        enviroment_test(ambiente)
        logging.info(f"Iniciando Playwright y lanzando el navegador: {browser_type}")
        self._playwright = sync_playwright().start()

        # Para cambiar entre diferentes navegadores soportados por Playwright:
        # - "chromium": Para Google Chrome, Microsoft Edge y Opera (valor por defecto).
        # - "firefox": Para Mozilla Firefox.
        # - "webkit": Para Safari (Apple WebKit).
        # - "all": Para iniciar chromium, firefox y webkit al mismo tiempo.
        #
        # Ejemplo de uso:
        # manager = BrowserManager(browser_type="firefox")
        if browser_type.lower() == "all":
            self.browsers = [
                self._playwright.chromium.launch(headless=headless, slow_mo=slow_mo),
                self._playwright.firefox.launch(headless=headless, slow_mo=slow_mo),
                self._playwright.webkit.launch(headless=headless, slow_mo=slow_mo)
            ]
            self.browser = MultiWrapper(self.browsers)

            self.contexts = [
                b.new_context(
                    locale="en-US",
                    timezone_id="America/New_York",
                    http_credentials=http_credentials,
                    record_video_dir="reports/"
                )
                for b in self.browsers
            ]
            self.context = MultiWrapper(self.contexts)
            self.page = MultiWrapper([c.new_page() for c in self.contexts])
        else:
            if browser_type.lower() == "firefox":
                self.browser = self._playwright.firefox.launch(headless=headless, slow_mo=slow_mo)
            elif browser_type.lower() == "webkit":
                self.browser = self._playwright.webkit.launch(headless=headless, slow_mo=slow_mo)
            else:
                # Por defecto iniciamos chromium
                self.browser = self._playwright.chromium.launch(headless=headless, slow_mo=slow_mo)

            # Forzar el locale a inglés y zona horaria genérica
            # Se agregan las credenciales HTTP si se proporcionan para manejar la autenticación básica
            # Se habilita la grabación de video en la carpeta 'reports/'
            self.context = self.browser.new_context(
                locale="en-US",
                timezone_id="America/New_York",
                http_credentials=http_credentials,
                record_video_dir="reports/"
            )
            self.page = self.context.new_page()

    def close(self):
        """
        Cierra el navegador y detiene la instancia de Playwright.
        """
        logging.info("Cerrando el navegador")
        self.browser.close()
        self._playwright.stop()


def enviroment_test(ambiente="qa"):
    """
    Carga las variables de entorno desde el archivo correspondiente al ambiente.
    Prioriza el parámetro 'ambiente' a menos que exista una variable de sistema 'ENVIRONMENT'.
    """
    logging.info(f"Iniciando en entorno: {ambiente}")

    environment = os.getenv('ENVIRONMENT', ambiente)
    dotenv_path = os.path.join('etc', f'.env.{environment}')

    if os.path.exists(dotenv_path):
        logging.info(f"Cargando variables de entorno desde: {dotenv_path}")
        load_dotenv(dotenv_path, override=True)
    else:
        logging.error(f"El archivo de entorno {dotenv_path} no existe.")
        # Opcionalmente cargar qa como fallback
        fallback_path = os.path.join('etc', '.env.qa')
        if os.path.exists(fallback_path):
            logging.info(f"Cargando ambiente de fallback (qa) desde: {fallback_path}")
            load_dotenv(fallback_path)

def get_http_credentials(ambiente="qa"):
    """Se obtienen las credencias en caso de que el explorador las necesite"""
    logging.info(f"Generando las http credentials del ambiente: {ambiente}")
    enviroment_test(ambiente)
    catalogos = Catalogs()

    http_creds = {
        "username": catalogos.env["HTTP_USER"],
        "password": catalogos.env["HTTP_PASS"]
    }
    return http_creds
