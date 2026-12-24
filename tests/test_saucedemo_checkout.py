import pytest
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from utils.data_loader import load_json_data

checkout_data = load_json_data("checkout_data.json")


def test_complete_checkout_workflow(logged_in_page: InventoryPage):
    valid_case = checkout_data["valid_checkout"]
    product_name = valid_case["product_name"]

    # 1. Add item & verify cart badge
    logged_in_page.add_product_to_cart(product_name)
    expect(logged_in_page.cart_badge).to_have_text("1")

    # 2. Verify item in cart & proceed to checkout
    cart_page = logged_in_page.go_to_cart()
    expect(cart_page.get_item_locator(product_name)).to_be_visible()
    checkout_page = cart_page.proceed_to_checkout()

    # 3. Fill customer details from JSON & complete order
    checkout_page.fill_customer_info(
        valid_case["first_name"],
        valid_case["last_name"],
        valid_case["postal_code"],
    )
    checkout_page.finish_order()
    expect(checkout_page.complete_header).to_have_text(valid_case["expected_confirmation"])


@pytest.mark.parametrize(
    "case",
    [pytest.param(item, id=item["id"]) for item in checkout_data["missing_fields"]],
)
def test_checkout_missing_required_fields(logged_in_page: InventoryPage, case: dict):
    product_name = checkout_data["valid_checkout"]["product_name"]

    checkout_page = (
        logged_in_page
        .add_product_to_cart(product_name)
        .go_to_cart()
        .proceed_to_checkout()
    )

    checkout_page.fill_customer_info(
        case["first_name"],
        case["last_name"],
        case["postal_code"],
    )

    expect(checkout_page.error_message).to_be_visible()
    expect(checkout_page.error_message).to_have_text(case["expected_error"])
