import os
import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.documentos_page import DocumentosPage
from pages.assinatura_page import AssinaturaPage

def test_fazer_upload_e_assinar_documento(page: Page):
    login_pg = LoginPage(page)
    doc_pg = DocumentosPage(page)
    sign_pg = AssinaturaPage(page)

    # Caminho do arquivo PDF para upload
    caminho_pdf = os.path.abspath("data/Contrato_Estagio_Teste.pdf")

    # 1. Login
    login_pg.acessar()
    login_pg.logar("automacao@d4sign.com.br", "d4sign123")
    
    # 2. Upload (Usando o ID do cofre que o seu Codegen pegou)
    doc_pg.realizar_upload("b7e2da0e-e4be-474f-a21b-121ce75fb5e2", caminho_pdf)

    # 3. Espera a navegação para a visualização (Linha 24 do Codegen)
    page.wait_for_url("**/viewblob/**", timeout=45000)
    
    # 4. Envio e Assinatura Final
    sign_pg.preparar_envio()
    sign_pg.realizar_assinatura("d4sign123")

    # Validação de sucesso
    expect(page.get_by_text("Seu documento foi assinado e finalizado", exact=False)).to_be_visible(timeout=15000)
    # 📸 Tira a foto da tela e salva na pasta do projeto
    page.screenshot(path="evidencia_assinatura_sucesso.png")
    print("🚀 VITÓRIA! Documento assinado com sucesso.")