import pytest
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage


def test_complete_checkout_workflow(logged_in_page: InventoryPage):
    product_name = "Sauce Labs Backpack"

    # 1. Add item & verify badge (already logged in via fixture!)
    logged_in_page.add_product_to_cart(product_name)
    expect(logged_in_page.cart_badge).to_have_text("1")

    # 2. Verify item in cart & checkout
    cart_page = logged_in_page.go_to_cart()
    expect(cart_page.get_item_locator(product_name)).to_be_visible()
    checkout_page = cart_page.proceed_to_checkout()

    # 3. Complete checkout & verify information
    checkout_page.fill_customer_info("John", "Doe", "54000")
    checkout_page.finish_order()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Doe", "54000", "Error: First Name is required"),
        ("John", "", "54000", "Error: Last Name is required"),
        ("John", "Doe", "", "Error: Postal Code is required"),
    ],
)
def test_checkout_missing_required_fields(
        logged_in_page: InventoryPage,
        first_name: str,
        last_name: str,
        postal_code: str,
        expected_error: str
):
    checkout_page = (
        logged_in_page
        .add_product_to_cart("Sauce Labs Backpack")
        .go_to_cart()
        .proceed_to_checkout()
    )
    checkout_page.fill_customer_info(first_name, last_name, postal_code)

    expect(checkout_page.error_message).to_be_visible()
    expect(checkout_page.error_message).to_have_text(expected_error)
