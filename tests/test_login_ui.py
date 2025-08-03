from services.ui_login_page import LoginPage

def test_login_ui(browser, config):
    login_page = LoginPage(browser)
    login_page.open(config["login_url"])
    login_page.login("demo_user", "demo_pass")
    assert login_page.is_login_successful()