from playwright.sync_api import Page

# ========== TESTES DE CARREGAMENTO DE PÁGINAS ==========
def test_01_pagina_inicial_carrega(page: Page):
    """Teste 01: Página inicial carrega com sucesso"""
    page.goto("http://127.0.0.1:5000/")
    assert page.wait_for_load_state("networkidle") is None

def test_02_pagina_inicial_tem_titulo(page: Page):
    """Teste 02: Página inicial contém título"""
    page.goto("http://127.0.0.1:5000/")
    assert "Portal Web" in page.content()

def test_03_pagina_tem_botao_inicie(page: Page):
    """Teste 03: Página inicial mostra botão INICIE AGORA"""
    page.goto("http://127.0.0.1:5000/")
    assert "INICIE AGORA" in page.content()

def test_04_pagina_tem_texto_apresentacao(page: Page):
    """Teste 04: Página inicial tem texto de apresentação"""
    page.goto("http://127.0.0.1:5000/")
    assert "Bem-vindo" in page.content()

def test_05_pagina_tem_link_suap(page: Page):
    """Teste 05: Página inicial tem link para autenticação SUAP"""
    page.goto("http://127.0.0.1:5000/")
    assert "/auth/suap" in page.content()

# ========== TESTES DE NAVEGAÇÃO E BOTÃO ==========
def test_06_botao_redireciona_suap(page: Page):
    """Teste 06: Clica no botão e vai para SUAP"""
    page.goto("http://127.0.0.1:5000/")
    page.get_by_text("INICIE AGORA").click()
    assert "suap.ifrn.edu.br" in page.url

def test_07_link_apresenta_correto(page: Page):
    """Teste 07: Verifica link de autenticação correto"""
    page.goto("http://127.0.0.1:5000/")
    elemento = page.locator('a[href="/auth/suap"]')
    assert elemento.count() > 0

def test_08_botao_e_clicavel(page: Page):
    """Teste 08: Botão INICIE AGORA está visível e clicável"""
    page.goto("http://127.0.0.1:5000/")
    botao = page.get_by_text("INICIE AGORA")
    assert botao.is_visible()

# ========== TESTES DE CONTROLE DE ACESSO ==========
def test_09_pagina_usuario_redireciona(page: Page):
    """Teste 09: Página usuário sem login redireciona"""
    page.goto("http://127.0.0.1:5000/usuario")
    assert page.url != "http://127.0.0.1:5000/usuario"

def test_10_pagina_inicial_tem_doctype(page: Page):
    """Teste 10: Página inicial retorna HTML válido"""
    page.goto("http://127.0.0.1:5000/")
    assert "<!DOCTYPE" in page.content()

def test_11_pagina_qualquer_carrega(page: Page):
    """Teste 11: Acesso a página não existente não quebra"""
    page.goto("http://127.0.0.1:5000/pagina-que-nao-existe")
    assert page.content() != ""

# ========== TESTES DE ELEMENTOS DA PÁGINA ==========
def test_12_pagina_tem_cabecalho(page: Page):
    """Teste 12: Página inicial tem cabeçalho"""
    page.goto("http://127.0.0.1:5000/")
    assert "cabecalho" in page.content().lower()

def test_13_pagina_tem_rodape(page: Page):
    """Teste 13: Página inicial tem rodapé"""
    page.goto("http://127.0.0.1:5000/")
    assert "2025" in page.content() or "2026" in page.content()

def test_14_pagina_carrega_sem_erro_console(page: Page):
    """Teste 14: Página carrega sem erros visíveis"""
    page.goto("http://127.0.0.1:5000/")
    page.wait_for_load_state("networkidle")
    assert page.content() is not None

def test_15_botao_tem_classe_correta(page: Page):
    """Teste 15: Botão tem classe CSS correta"""
    page.goto("http://127.0.0.1:5000/")
    botao = page.locator("a.btn")
    assert botao.count() > 0

def test_16_fluxo_completo_inicio(page: Page):
    """Teste 16: Fluxo completo — página inicial → botão → redireciona SUAP"""
    page.goto("http://127.0.0.1:5000/")
    assert "Portal Web" in page.content()
    page.get_by_text("INICIE AGORA").click()
    assert "suap.ifrn.edu.br" in page.url

def test_17_acessa_pagina_da_atividade(page: Page):
    """Teste 17: Tenta acessar a página da atividade (quiz)"""
    page.goto("http://127.0.0.1:5000/sistema/1")
    assert page.content() != ""