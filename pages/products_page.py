from playwright.sync_api import Page


class ProductsPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.search_input = page.get_by_role("textbox", name="Search Product")
        self.search_btn = page.locator("#submit_search")
        self.searched_heading = page.get_by_role("heading", name="Searched Products")
        self.product_cards = page.locator(".product-image-wrapper")

    # Navigation Method
    def navigate(self):
        self.page.goto("/products")

    # Reusable Search Method
    def search_product(self, product_name: str):
        self.search_input.fill(product_name)
        self.search_btn.click()