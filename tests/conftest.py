import pytest
from playwright.sync_api import Playwright


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright):
    # Modifying behavior because SauceDemo uses "data-test" instead of  "data-testid"
    playwright.selectors.set_test_id_attribute("data-test")
