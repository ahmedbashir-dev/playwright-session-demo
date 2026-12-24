from playwright.sync_api import Page
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Step 1: Information
        self.firstname_input = page.get_by_test_id("firstName")
        self.lastname_input = page.get_by_placeholder("Last Name")
        self.postal_code_input = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.error_message = page.get_by_test_id("error")

        # Step 2: Overview & complete
        self.finish_button = page.get_by_role("button", name="Finish")
        self.complete_header = page.get_by_test_id("complete-header")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str):
        self.firstname_input.fill(first_name)
        self.lastname_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()
        return self

    def finish_order(self):
        self.finish_button.click()
        return self
