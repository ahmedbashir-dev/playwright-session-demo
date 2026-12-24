import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from utils.data_loader import load_json_data

login_data = load_json_data("login_data.json")


def test_valid_login(login_page: LoginPage):
    inventory_page = login_page.login("standard_user", "secret_sauce")
    expect(inventory_page.page_title).to_have_text("Products")


@pytest.mark.parametrize(
    "case",
    [pytest.param(item, id=item['id']) for item in login_data['invalid_logins']]
)
def test_invalid_login_scenarios(login_page: LoginPage, case: dict):
    login_page.login(case['username'], case['password'])

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text(case["expected_error"])

