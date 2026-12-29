import re
from playwright.sync_api import Page, expect


class CartPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Cart Table Locators
        self.cart_rows = page.locator("#cart_info_table tbody tr")
        self.empty_cart_msg = page.get_by_text("Cart is empty!")

        # Checkout Locators
        self.proceed_to_checkout_btn = page.get_by_text("Proceed To Checkout")
        self.register_login_link = page.get_by_role("link", name="Register / Login")

    # Helper methods to get price, quantity, and total for a specific cart row (0-based index)
    def get_row_price(self, index: int):
        return self.cart_rows.nth(index).locator(".cart_price p")

    def get_row_quantity(self, index: int):
        return self.cart_rows.nth(index).locator(".cart_quantity button")

    def get_row_total(self, index: int):
        return self.cart_rows.nth(index).locator(".cart_total_price")

    # Remove a product from the cart by its row index (retries if JS listener wasn't attached yet)
    def remove_product_by_index(self, index: int = 0):
        self.page.wait_for_load_state("load")
        initial_count = self.cart_rows.count()
        delete_btn = self.cart_rows.nth(index).locator(".cart_quantity_delete")
        expect(delete_btn).to_be_visible()

        for _ in range(3):
            delete_btn.click()
            try:
                expect(self.cart_rows).to_have_count(initial_count - 1, timeout=4000)
                return
            except AssertionError:
                self.page.wait_for_timeout(500)

    # Checkout process (retries if JS redirect/modal wasn't attached yet)
    def proceed_to_checkout(self):
        self.page.wait_for_load_state("load")
        expect(self.proceed_to_checkout_btn).to_be_visible()

        for _ in range(3):
            self.proceed_to_checkout_btn.click()
            try:
                expect(self.page).to_have_url(re.compile(r"/checkout"), timeout=4000)
                return
            except AssertionError:
                if self.register_login_link.is_visible():
                    return
                self.page.wait_for_timeout(500)

    def click_register_login(self):
        self.register_login_link.click()