from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def acessar(self):
        self.page.goto("https://secure.d4sign.com.br/login")

    def logar(self, email, senha):
        self.page.locator("#Email").fill(email)
        self.page.locator("#Passwd").fill(senha)
        self.page.get_by_role("button", name="Entrar").click()