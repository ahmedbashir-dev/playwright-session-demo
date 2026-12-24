from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from config.config import config

class LoginPage(BasePage):


    def __init__(self, page: Page):
        super().__init__(page)
        # Define locators in __init__ (Playwright locators are lazy, they do not query DOM until used)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_banner = page.get_by_role("alert")

    def load(self):
        self.open(config.BASE_URL)
        return self

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return InventoryPage(self.page)

