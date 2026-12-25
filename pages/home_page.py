from playwright.sync_api import Page


class HomePage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Header Navigation Locators (scoped to #header to avoid strict mode errors)
        self.signup_login_link = page.locator("#header").get_by_role("link", name="Signup / Login")
        self.products_link = page.locator("#header").get_by_role("link", name="Products")
        self.test_cases_link = page.locator("#header").get_by_role("link", name="Test Cases")

    # Navigation Method
    def navigate(self):
        self.page.goto("/")

    # Action Methods
    def go_to_login(self):
        self.signup_login_link.click()

    def go_to_products(self):
        self.products_link.click()

    def go_to_test_cases(self):
        self.test_cases_link.click()