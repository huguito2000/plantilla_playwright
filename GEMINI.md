# GEMINI.md - Mandatos y Seguimiento

Este archivo registra las decisiones arquitectónicas, mandatos de usuario y el progreso del proyecto.

## Mandatos del Usuario
- **Estructura:** Seguir patrón Page Object Model (POM).
- **Localizadores:** Mantener constantes de elementos en `src/locators/`.
- **Código:** Funciones en inglés, comentarios en español.
- **Documentación:** Actualizar `README.md` y `GEMINI.md` con cada cambio relevante.
- **Mejores Prácticas:**
    - Uso de `pytest-playwright` para gestión de fixtures.
    - Selectores robustos (preferir `data-testid`, `role` o etiquetas semánticas).
    - Esperas automáticas de Playwright.

## Estado del Proyecto
- [x] Inicialización de estructura de carpetas (`src/`, `tests/`).
- [x] Configuración de `requirements.txt`.
- [x] Documentación inicial (`README.md`, `GEMINI.md`).
- [x] Implementación de `BasePage` y `LoginLocators`.
- [x] Creación de `LoginPage` (Ejemplo POM).
- [x] Estructura de paquetes configurada con `__init__.py`.
- [x] Script de prueba de ejemplo en `tests/`.
- [x] Configuración de reportes (screenshots y videos en `/reports`).
- [x] Funciones de Screenshot y Scroll (Elemento, Up, Down, Left, Right) en `BasePage`.
- [x] Creación de archivo `.gitignore`.

## Notas de Desarrollo
- Se ha establecido la base del proyecto siguiendo las mejores prácticas de Playwright y Python.
- Los localizadores se encuentran centralizados para facilitar el mantenimiento.
- El código sigue la convención de nombres en inglés y comentarios en español.
- Se ha configurado `pytest.ini` para que los artefactos de prueba se guarden en `reports/`.
