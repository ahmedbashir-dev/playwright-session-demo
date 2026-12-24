import base64
import pytest

from playwright.sync_api import Playwright, Page

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config.config import config


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        page: Page = item.funcargs.get("page")
        if page and pytest_html:
            screenshot_bytes = page.screenshot()
            encoded = base64.b64encode(screenshot_bytes).decode("utf-8")
            extras.append(pytest_html.extras.png(encoded))

    report.extras = extras


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright):
    # Modifying behavior because SauceDemo uses "data-test" instead of  "data-testid"
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Opens SauceDemo and returns a ready-to-use LoginPage"""
    return LoginPage(page).load()


@pytest.fixture
def logged_in_page(login_page: LoginPage) -> InventoryPage:
    """Logs in with standard_user and returns the InventoryPage"""
    return login_page.login(config.STANDARD_USER, config.STANDARD_PASSWORD)

