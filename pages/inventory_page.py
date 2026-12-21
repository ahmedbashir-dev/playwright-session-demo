from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title = page.get_by_test_id("title")
        self.inventory_items = page.locator(".inventory_item")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.cart_link = page.get_by_test_id("shopping-cart-link")

    def add_product_to_cart(self, product_name: str):
        product_card = self.inventory_items.filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        product_card.get_by_role("button", name="Add to cart").click()
        return self

    def go_to_cart(self) -> CartPage:
        self.cart_link.click()
        return CartPage(self.page)
