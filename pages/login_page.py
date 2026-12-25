from playwright.sync_api import Page


class LoginPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.email_input = page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_btn = page.get_by_role("button", name="Login")
        self.error_msg = page.get_by_text("Your email or password is incorrect!")

    # Navigation Method
    def navigate(self):
        self.page.goto("/login")

    # Reusable Login Method
    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_btn.click()