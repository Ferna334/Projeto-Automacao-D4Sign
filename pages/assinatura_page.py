from playwright.sync_api import Page
import re

class AssinaturaPage:
    def __init__(self, page: Page):
        self.page = page

    def preparar_envio(self):
        print("Log: Iniciando fluxo de envio...")
        
        # 1. Remover o backdrop bloqueador (Linha 20 do Codegen)
        # SÓ AVANÇA SE CONSEGUIR CLICAR NO BACKDROP OU SE ELE SUMIR SOZINHO
        print("Log: Removendo backdrop bloqueador da D4Sign...")
        try:
            # Esperamos o backdrop aparecer
            backdrop = self.page.locator(".modal-backdrop")
            backdrop.wait_for(state="attached", timeout=10000)
            
            # Clicamos nele exatamente como o Codegen gravou
            backdrop.click(force=True)
            self.page.wait_for_timeout(1000)
            
            # Ocultamos ele via JS para ter certeza que não vai bloquear o resto
            backdrop.evaluate("node => node.style.display = 'none'")
        except Exception as e:
            print("Log: Backdrop não encontrado ou já removido. Seguindo fluxo...")

        # 2. Incluir e-mail (Linha 21 do Codegen)
        print("Log: Clicando em 'Incluir meu e-mail'...")
        self.page.get_by_role("link", name="Incluir meu e-mail").click()
        
        # Carregamento para o campo de e-mail aparecer
        self.page.wait_for_timeout(2000) 

        # 3. Enviar para assinatura (Linha 22 do Codegen)
        print("Log: Clicando no botão 'Enviar para assinatura'...")
        btn_enviar = self.page.get_by_role("button", name="Enviar para assinatura")
        btn_enviar.wait_for(state="visible", timeout=10000)
        btn_enviar.click()

        # 4. Modal de Confirmação (Linha 23 do Codegen)
        print("Log: Confirmando no modal azul...")
        btn_salvar = self.page.locator("#btnSalvarDocumento")
        btn_salvar.wait_for(state="visible", timeout=15000)
        btn_salvar.click()
        
        # Pausa para o modal fechar
        self.page.wait_for_timeout(2000)

    def realizar_assinatura(self, senha):
        print("Log: Iniciando assinatura final...")
        
        # 1. Botão Verde Assinar (Linha 24 do Codegen)
        btn_assinar = self.page.get_by_role("button", name="Assinar", exact=True)
        btn_assinar.wait_for(state="visible", timeout=15000)
        btn_assinar.click()

        # 2. Senha (Linhas 25-26 do Codegen)
        campo_senha = self.page.get_by_role("textbox", name="Senha da conta")
        campo_senha.wait_for(state="visible")
        campo_senha.fill(senha)

        # 3. Confirmação (Linha 27 do Codegen)
        self.page.get_by_role("button", name="Estou De Acordo - Assinar").click()