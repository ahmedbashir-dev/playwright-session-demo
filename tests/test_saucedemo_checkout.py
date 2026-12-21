from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_complete_checkout_workflow(page: Page):
    product_name = "Sauce Labs Bike Light"
    # 1 - Login
    login_page = LoginPage(page).load()
    inventory_page = login_page.login("standard_user", "secret_sauce")
    expect(inventory_page.page_title).to_have_text("Products")

    # 2 - Add product
    inventory_page.add_product_to_cart(product_name)
    expect(inventory_page.cart_badge).to_have_text("1")

    # 3 - Verify item in cart & checkout
    cart_page = inventory_page.go_to_cart()
    expect(cart_page.get_item_locator(product_name)).to_be_visible()
    checkout_page = cart_page.proceed_to_checkout()

    # 4 - Complete checkout & verify
    checkout_page.fill_customer_info("John", "Doe", "54000")
    checkout_page.finish_order()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
