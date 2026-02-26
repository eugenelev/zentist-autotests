"""Secure Page (/secure) — защищённая зона после логина."""
from typing import TYPE_CHECKING

from pages.base import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Page


class SecurePage(BasePage):
    def __init__(self, page: "Page", base_url: str):
        super().__init__(page, base_url)
        self.content = self.page.locator("#content")
        self.secure_area_heading_locator = self.content.locator("h2").filter(has_text="Secure Area").first
        self.welcome_text_locator = self.content.get_by_text("Welcome to the Secure Area")
        self.logout_locator = self.page.get_by_role("link", name="Logout")
        self.flash_locator = self.page.locator("#flash")

    def get_flash_text(self) -> str:
        """Текст из #flash (успешный вход и т.д.)."""
        return self.flash_locator.inner_text()

    def logout(self) -> None:
        self.logout_locator.click()
