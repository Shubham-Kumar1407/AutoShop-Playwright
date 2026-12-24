from playwright.sync_api import Page

class HomePage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.signup_login_link = page.get_by_role("link", name="Signup / Login")
        self.products_link = page.get_by_role("link", name="Products")

    # Navigation Method
    def navigate(self):
        self.page.goto("/")

    # Action Method
    def go_to_login(self):
        self.signup_login_link.click()

    def go_to_products(self):
        self.products_link.click()