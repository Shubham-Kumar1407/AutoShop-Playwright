from playwright.sync_api import Page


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

    # Remove a product from the cart by its row index (default: first row)
    def remove_product_by_index(self, index: int = 0):
        self.cart_rows.nth(index).locator(".cart_quantity_delete").click()

    # checkout process
    def proceed_to_checkout(self):
        self.proceed_to_checkout_btn.click()

    def click_register_login(self):
        self.register_login_link.click()

    