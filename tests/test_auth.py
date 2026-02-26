"""Auth: Scenario 2 (invalid creds), Scenario 3 (login/logout), fixture demo, redirect from /secure."""
import allure
import pytest

from pages.login import LoginPage
from pages.main import MainPage
from pages.secure import SecurePage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.auth
@allure.epic("Auth")
@allure.feature("Authenticated page fixture")
@allure.title("Authenticated page fixture")
def test_authenticated_page_fixture(authenticated_page, base_url):
    """Демонстрация фикстуры: запрашиваем authenticated_page и проверяем, что мы на /secure с контентом."""
    with allure.step("Assert user is on /secure page"):
        assert "/secure" in authenticated_page.url

    with allure.step("Assert secure page has expected content"):
        secure = SecurePage(authenticated_page, base_url)
        secure.secure_area_heading_locator.scroll_into_view_if_needed()
        assert secure.secure_area_heading_locator.is_visible()
        assert secure.welcome_text_locator.is_visible()


class TestAuth:
    """Before each: main_page, login_page, secure_page создаются из page и base_url."""

    @pytest.fixture(autouse=True)
    def init_pages(self, page, base_url):
        self.page = page
        self.base_url = base_url
        self.main_page = MainPage(page, base_url)
        self.login_page = LoginPage(page, base_url)
        self.secure_page = SecurePage(page, base_url)

    @pytest.mark.regression
    @pytest.mark.auth
    @allure.epic("Auth")
    @allure.feature("Scenario 2 - Login Page (invalid credentials)")
    @allure.title("Login with invalid credentials fails")
    @pytest.mark.parametrize(
        "username,password,expected_error_message",
        [
            ("wrong", "wrong", "Your username is invalid!"),
            ("tomsmith", "wrong", "Your password is invalid!"),
            ("", "SuperSecretPassword!", "Your username is invalid!"),
            ("tomsmith", "", "Your password is invalid!"),
            ("", "", "Your username is invalid!"),
            ("<script>", "test", "Your username is invalid!"),
        ],
    )
    def test_login_with_invalid_credentials_fails(self, username, password, expected_error_message):
        """Ввод пары логин/пароль и нажатие Login → проверка сообщения об ошибке из #flash."""
        with allure.step("Open Main Page"):
            self.main_page.goto_main()

        with allure.step("Navigate to Login Page by clicking on 'Form Authentication' link"):
            self.main_page.go_to_login_via_form_authentication_link()

        with allure.step("Enter credentials and click Login"):
            self.login_page.login(username, password)

        with allure.step("Assert on login page and flash contains expected error"):
            assert "/login" in self.page.url
            flash_text = self.login_page.get_flash_text()
            assert expected_error_message in flash_text, f"Expected '{expected_error_message}' in flash, got: {flash_text!r}"

    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.auth
    @allure.epic("Auth")
    @allure.feature("Scenario 3 - Login to the site")
    @allure.title("Login, then logout and verify on login page")
    def test_login_then_logout_and_verify_on_login_page(self, credentials):
        """Open Login page → Login with valid credentials → assert /secure → assert title and content → Logout → assert logged out (on login page, form visible)."""
        with allure.step("Open Login page"):
            self.login_page.goto_login()

        with allure.step("Login with valid credentials"):
            self.page.on("dialog", lambda dialog: dialog.accept())
            self.login_page.login(credentials["username"], credentials["password"])

        with allure.step("Assert user is on the /secure page"):
            assert "/secure" in self.page.url
            assert self.secure_page.secure_area_heading_locator.is_visible()
            assert self.secure_page.welcome_text_locator.is_visible()

        with allure.step("Assert page has title and content"):
            assert self.page.title() == "The Internet"
            assert "Secure Area" in self.secure_page.secure_area_heading_locator.inner_text()
            assert "Welcome" in self.secure_page.welcome_text_locator.inner_text()

        with allure.step("Assert page has 'Logout' button"):
            assert self.secure_page.logout_locator.is_visible()

        with allure.step("Logout"):
            self.secure_page.logout()

        with allure.step("Assert user logged out — on login page with username, password and Login button"):
            assert "/login" in self.page.url
            assert self.login_page.is_on_login_page()

    @pytest.mark.regression
    @pytest.mark.auth
    @allure.epic("Auth")
    @allure.feature("Redirect from /secure without auth")
    @allure.title("Secure redirects to login with message without auth")
    def test_secure_redirects_to_login_with_message_without_auth(self):
        """Open /secure without login → redirect to login page → text 'You must login to view the secure area!'."""
        with allure.step("Open /secure without logging in"):
            self.page.goto(f"{self.base_url}/secure")

        with allure.step("Assert redirected to login page"):
            assert "/login" in self.page.url

        with allure.step("Assert flash contains 'You must login to view the secure area!'"):
            flash_text = self.login_page.get_flash_text()
            assert "You must login to view the secure area!" in flash_text
