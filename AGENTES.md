# AGENTES.md - Mandatos y Seguimiento

Este archivo registra las decisiones arquitectónicas, mandatos de usuario y el progreso del proyecto.

## Mandatos del Usuario

- **Agente:** Usar el idioma español siempre.
  - **Agente:** Procura no modificar las clases o metodos que esten dentro de la carpeta src. que serán los metodos 
  happy path. Solo que el usuario solicite modificar dichas clases, metodos o funciones.
- **Agente:** Mostrar en la consola las acciones a realizar para que el usuario autorice los cambios antes de ejecutar
- **Estructura:** Seguir patrón Page Object Model (POM).
- **Localizadores:** Mantener constantes de elementos en `src/locators/`.
  - **Localizadores de Test:** Todos los localizadores utilizados en las pruebas deben ser definidos dentro de la carpeta `src/locators/` en su archivo correspondiente, acompañados de un comentario claro que especifique a qué sección de la pantalla pertenecen y que son exclusivos para pruebas.

- **Código:** Funciones/Metodos en inglés, comentarios en español.
- **Pruebas:** Mantener scripts de prueba separados por módulo/funcionalidad para mejorar la mantenibilidad.
- **Documentación:** Actualizar `README.md` y `AGENTES.md` con cada cambio relevante.
- **Mejores Prácticas:**
    - Uso de `pytest-playwright` para gestión de fixtures.
    - Selectores robustos (preferir `data-testid`, `role` o etiquetas semánticas).
    - Esperas automáticas de Playwright.

## Estado Actual del Proyecto
- [x] **Arquitectura Base:** Estructura de carpetas (`src/`, `test/`, `resources/`, `etc/`) definida y funcional.
- [x] **Gestión de Entornos:** Implementación de carga dinámica de variables desde `etc/.env.qa` a través de `DataService` y `Catalogs`.
- [x] **Manejo de Navegador:** `BrowserManager` centraliza la inicialización de Playwright, soportando **Basic Auth** a nivel de contexto.
- [x] **BasePage:** Funcionalidades de Screenshot y Scroll (Elemento, Up, Down, Left, Right) implementadas.
- [x] **Módulo Login:** Implementado con lógica de scroll persistente hasta detectar el footer.
- [x] **Grabación de Video:** Configurada tanto en `BrowserManager` como en `pytest.ini` para almacenar videos en la carpeta `reports/`.
- [x] **Reporteo:** Generación de archivos log en `tmp/logs/` y reportes interactivos HTML con Plotly en `reports/`.
- [x] **Pruebas E2E de Login:** Suite completa de pruebas en [test/test_login.py](file:///C:/Users/inn-QA-02/PycharmProjects/Kreditera/test/test_login.py) y [conftest.py](file:///C:/Users/inn-QA-02/PycharmProjects/Kreditera/test/conftest.py) para el flujo de autenticación, cubriendo:
    - **Happy Path:** Credenciales correctas por defecto.
    - **Validación Negativa:** Credenciales incorrectas, campos requeridos vacíos, formato inválido de correo y contraseñas con caracteres secuenciales (ej. `1234`, `abcd`).
    - **Seguridad:** Inyecciones de código SQL e intentos de XSS.
    - **Flujos Especiales:** Recuperar contraseña, lockout (simulación de bloqueo en `step_bloqueo_login`) e inspección de páginas legales.
- [x] **Actualización de Dependencias:** Generación y estandarización del archivo de requerimientos [etc/requirements.txt](file:///C:/Users/inn-QA-02/PycharmProjects/Kreditera/etc/requirements.txt) en codificación UTF-8, garantizando portabilidad y compatibilidad en Windows sin conflictos de compilación de C++ (ej. `greenlet`).

## Notas de Desarrollo & Decisiones Técnicas
- **Autenticación:** Se utiliza `http_credentials` en `browser.new_context` para manejar ventanas emergentes de autenticación básica de forma nativa.
- **Datos Aleatorios:** Se utiliza `DataService` para extraer nombres, apellidos y correos desde `resources/jsons/data.json`, permitiendo pruebas variadas.
- **Scroll Robusto:** El flujo de login incluye un bucle que desplaza la página hacia abajo hasta que el footer es visible, mitigando problemas de carga asíncrona.
- **Validación de Botón Deshabilitado:** Los componentes personalizados de Angular `<app-button>` actúan como contenedores host y no se deshabilitan por sí mismos (su propiedad `is_disabled()` es `False`). La comprobación se realiza inspeccionando el elemento interno del botón: `auth_admin.iniciar.locator("button").is_disabled()`.
- **Contención en Pruebas de Seguridad:** Para evitar que las inyecciones SQL o XSS causen timeouts debido a un botón de inicio de sesión deshabilitado por el frontend, las aserciones evalúan de forma híbrida: se considera exitoso si el frontend bloquea la entrada (botón deshabilitado/mensajes de error de patrón) o si, en caso de enviarse, el backend deniega el acceso mostrando de forma segura la alerta de credenciales inválidas.
- **Integración Continua:** Preparado para ejecución en modo `headless` configurable desde `Browser.get_page()`.
