"""Login Page (/login) — форма входа."""
from typing import TYPE_CHECKING

from pages.base import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Page


class LoginPage(BasePage):
    def __init__(self, page: "Page", base_url: str):
        super().__init__(page, base_url)
        self.username_locator = self.page.locator("#username")
        self.password_locator = self.page.locator("#password")
        self.login_button_locator = self.page.get_by_role("button", name="Login")
        self.flash_locator = self.page.locator("#flash")

    def goto_login(self) -> None:
        self.goto("/login")
        self.page.wait_for_load_state("domcontentloaded")

    def login(self, username: str, password: str) -> None:
        """Ввод логина/пароля и нажатие Login."""
        self.username_locator.fill(username)
        self.password_locator.fill(password)
        self.login_button_locator.click()

    def get_flash_text(self) -> str:
        """Текст из блока #flash (ошибка или сообщение редиректа)."""
        return self.flash_locator.inner_text()

    def is_on_login_page(self) -> bool:
        """Проверка: на странице есть форма входа (username, password, кнопка Login)."""
        return (
            self.username_locator.is_visible()
            and self.password_locator.is_visible()
            and self.login_button_locator.is_visible()
        )
