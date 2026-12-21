from playwright.sync_api import Page, expect


def test_login_valid(page: Page):
    page.goto("https://saucedemo.com/")
    page.get_by_placeholder("Username").type("standard_user", delay=300)
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")