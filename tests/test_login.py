from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def acessar(self):
        self.page.goto("https://secure.d4sign.com.br/login")
        # Espera a página carregar antes de tentar interagir
        self.page.wait_for_load_state("networkidle")

    def logar(self, email, senha):
        # O Codegen fez um clique antes de preencher, isso da tempo para o campo no site
        self.page.locator("#Email").click()
        self.page.locator("#Email").fill(email)
        
        # O mesmo para a senha
        self.page.locator("#Passwd").click()
        self.page.locator("#Passwd").fill(senha)
        
        # Como o tempo humano de mover o mouse
        self.page.wait_for_timeout(500)
        
        self.page.get_by_role("button", name="Entrar").click()