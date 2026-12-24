import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_valid_login(login_page: LoginPage):
    inventory_page = login_page.login("standard_user", "secret_sauce")
    expect(inventory_page.page_title).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
        ("standard_user", "wrong_password", "Username and password do not match any user in this service"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ]
)
def test_invalid_login_scenarios(login_page: LoginPage, username: str, password: str, expected_error: str):
    login_page.login(username, password)

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text(expected_error)

