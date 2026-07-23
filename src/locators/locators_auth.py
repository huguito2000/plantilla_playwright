class LocatorsAuth:

    EMAIL = ["textbox", "ejemplo@ejemplo.com"]
    PASSWD = "input[type=\"password\"]"
    OJO = ["button", "visibility"]
    ENTRAR = ["button", "Entrar"]

#page.get_by_role("textbox", name="ejemplo@ejemplo.com").click()
#page.locator("input[type=\"password\"]").click()
#page.get_by_role("button", name="visibility").click()
#page.get_by_role("button", name="Entrar").click()


#Olvide mi contraseña
#page.get_by_role("link", name="¿Olvidaste tu contraseña?").click()
