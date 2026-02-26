"""Scenario 1 — Main Page: title, Fork me on Github, 44 links."""
import allure
import pytest

from pages.main import MainPage


@pytest.mark.smoke
@pytest.mark.regression
@allure.epic("Main Page")
@allure.feature("Scenario 1 - Main Page")
@allure.title("Main page: title 'The Internet', Fork me on GitHub visible, 44 example links in content")
def test_main_page_has_title_and_fork_me_and_44_links(page, base_url):
    """Open Main Page → Assert page has title → Fork me on Github → 44 links."""
    main = MainPage(page, base_url)

    with allure.step("Open Main Page"):
        main.goto_main()

    with allure.step("Assert page has title"):
        title = page.title()
        assert title == "The Internet", f"Expected title 'The Internet', got '{title}'"

    with allure.step("Assert page has 'Fork me on Github' element"):
        assert main.fork_me_on_github_locator.is_visible(), "Fork me on GitHub link should be visible"

    with allure.step("Assert page content contains 44 links"):
        count = main.get_example_links_count()
        assert count == 44, f"Expected 44 example links, got {count}"
