from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.get_by_role("button", name="Checkout")

    def get_item_locator(self, product_name: str):
        return self.cart_items.filter(
         has=self.page.get_by_text(product_name, exact=True)
        )

    def proceed_to_checkout(self):
        self.checkout_button.click()
        return CheckoutPage(self.page)