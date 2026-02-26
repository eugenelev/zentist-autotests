"""Базовый Page Object: переход по base_url + path."""
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: "Page", base_url: str | None):
        self.page = page
        self.base_url = (base_url or "").rstrip("/") or "https://the-internet.herokuapp.com"

    def goto(self, path: str = "/") -> None:
        """Переход на base_url + path (path — относительный, например /login)."""
        if not path.startswith("/"):
            path = "/" + path
        self.page.goto(self.base_url + path)
