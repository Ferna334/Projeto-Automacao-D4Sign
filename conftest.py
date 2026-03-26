import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        # Aqui você escolhe o navegador (chromium, firefox ou webkit)
        browser = p.chromium.launch(headless=False) # Para ver o navegador abrindo
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()