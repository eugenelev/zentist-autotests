"""Main Page (/) — главная the-internet.herokuapp.com."""
from typing import TYPE_CHECKING

from pages.base import BasePage

if TYPE_CHECKING:
    from playwright.sync_api import Page



class MainPage(BasePage):
    def __init__(self, page: "Page", base_url: str):
        super().__init__(page, base_url)
        self.fork_me_on_github_locator = self.page.get_by_alt_text("Fork me on GitHub")
        self.form_authentication_link_locator = self.page.get_by_role("link", name="Form Authentication")
        self.example_links_locator = self.page.locator("#content ul li a")

    def goto_main(self) -> None:
        self.goto("/")
        self.page.wait_for_load_state("domcontentloaded")

    def go_to_login_via_form_authentication_link(self) -> None:
        """Переход на страницу логина по клику «Form Authentication» (как пользователь)."""
        self.form_authentication_link_locator.click()

    def get_example_links_count(self) -> int:
        """Количество ссылок в блоке примеров (ожидаем 44)."""
        return self.example_links_locator.count()
