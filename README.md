# 🤖 Automação D4Sign com Playwright

## 📝 Sobre o Projeto:
Este é um projeto de automação de testes End-to-End (E2E) construído do zero, para enviar um documento e assinar na plataforma **D4Sign**. 
O robô simula o comportamento de um usuário real realizando login, fazendo upload de um documento (PDF), incluindo signatários, lidando com pop-ups complexos (modais invisíveis) e finalizando a assinatura digital.

## 🛠️ Tecnologias Utilizadas
* **Python** (Linguagem de programação)
* **Playwright** (Framework de automação web - extremamente rápido e robusto)
* **Pytest** (Motor para rodar os testes e fazer as validações)
* **Pytest-HTML** (Para gerar relatórios visuais de execução)
* **Padrão de Projeto:** Page Object Model (POM)

---

## 🗺️ Mapa das Pastas (Arquitetura)

Para manter o código limpo e escalável, o projeto foi dividido da seguinte forma:

* 📁 **`data/`**: Guarda os arquivos de massa de dados usados nos testes, no caso o pdf (ex: `Contrato_Estagio_Teste.pdf`).
* 📁 **`pages/`**: Onde o robô "aprende" a usar o (Page Objects). Contém a lógica de mapeamento de elementos e cliques (`login_page.py`, `documentos_page.py`, `assinatura_page.py`).
* 📁 **`tests/`**: Onde ficam os cenários de teste reais (`test_login.py`, `test_documentos.py`).
* 📁 **`evidencias/`**: Onde são salvos os relatórios em HTML e os *screenshots* (fotos) de sucesso ou falha.

*(Nota: As pastas `__pycache__` e `.pytest_cache` são geradas automaticamente pelo sistema para otimização de velocidade e memória, e são ignoradas pelo Git).*

---

## 🚀 Como Instalar e Configurar

1. **Clone o repositório** (se estiver baixando do GitHub):
   ```bash
   git clone <URL_DO_SEU_REPOSITORIO>
Instale as bibliotecas necessárias:
No terminal do VS Code, rode os seguintes comandos:

Bash
pip install pytest playwright pytest-html

Instale os navegadores do Playwright:

Bash
playwright install chromium
▶️ Como Rodar os Testes
Para ver o robô trabalhando ao vivo (com a tela do navegador aberta), utilize os comandos abaixo no terminal:

1. Rodar apenas o teste de Login:

Bash
pytest tests/test_login.py --headed -s

2. Rodar o fluxo completo de Documentos e Assinatura:

Bash
pytest tests/test_documentos.py --headed -s


3. Rodar tudo e gerar o Relatório HTML com evidências:

Bash
pytest tests/ --headed -s --html=evidencias/relatorio.html --self-contained-html

Após a execução do comando acima, basta ir na pasta evidencias e abrir o arquivo relatorio.html no seu navegador para ver o resultado formatado!

💡 Desafios Superados
Durante o desenvolvimento, a plataforma da D4Sign apresentou pop-ups dinâmicos (como o balão de "Novidade!") e camadas invisíveis (.modal-backdrop).
O projeto foi adaptado para lidar com esses bloqueadores visuais utilizando esperas inteligentes e estratégias avançadas para garantir que a automação não travasse.


