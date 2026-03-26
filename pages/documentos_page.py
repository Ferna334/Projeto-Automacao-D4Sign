from playwright.sync_api import Page

class DocumentosPage:
    def __init__(self, page: Page):
        self.page = page

    def realizar_upload(self, cofre_id, caminho_arquivo):
        # O Codegen usou um link com o nome "Enviar novo documento Clique", então vamos usar isso para garantir que estamos interagindo com o elemento certo
        self.page.get_by_role("link", name="Enviar novo documento Clique").click()
        self.page.get_by_role("combobox").select_option(cofre_id)
        
        # O Codegen usou o nome do botão "Choose File" para o input de upload, então vamos usar isso para garantir que estamos interagindo com o elemento certo
        self.page.get_by_role("button", name="Choose File").set_input_files(caminho_arquivo)
        
        # Carregamento para o upload processar e a página navegar para a visualização do documento
        self.page.wait_for_timeout(3000)