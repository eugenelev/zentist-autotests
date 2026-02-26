"""Общие фикстуры: браузер, страница, base_url, credentials, authenticated_page."""
import os

import pytest
from dotenv import load_dotenv

from pages.login import LoginPage
from pages.main import MainPage

load_dotenv()

# Default base URL when not set via --base-url / PYTEST_BASE_URL / BASE_URL (e.g. under xdist)
DEFAULT_BASE_URL = "https://the-internet.herokuapp.com"


@pytest.fixture(scope="session")
def base_url():
    """Base URL для стенда: из BASE_URL или дефолт."""
    return (os.getenv("BASE_URL") or DEFAULT_BASE_URL).rstrip("/")


@pytest.fixture
def credentials():
    """Login credentials from env (LOGIN, PASSWORD) with defaults for the-internet.herokuapp.com."""
    return {
        "username": (os.getenv("LOGIN") or "").strip() or "tomsmith",
        "password": (os.getenv("PASSWORD") or "").strip() or "SuperSecretPassword!",
    }


@pytest.fixture
def authenticated_page(page, base_url, credentials):
    """
    Фикстура: выполняет успешный логин (Main → Form Authentication → ввод кредов)
    и отдаёт страницу уже на /secure. При появлении JS alert/dialog (например Google
    Password Manager) закрывает через dialog.accept().
    """
    main = MainPage(page, base_url)
    login_page = LoginPage(page, base_url)
    main.goto_main()
    main.go_to_login_via_form_authentication_link()
    login_page.login(credentials["username"], credentials["password"])
    page.wait_for_url("**/secure**", timeout=10000)
    yield page
