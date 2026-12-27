from playwright.sync_api import Page


class SignupPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Navigation
        self.signup_login_link = page.get_by_role("link", name="Signup / Login")

        # New User Signup Locators
        self.new_user_signup_heading = page.get_by_role("heading", name="New User Signup!")
        self.signup_name_input = page.get_by_role("textbox", name="Name")
        self.signup_email_input = (
            page.locator("form").filter(has_text="Signup").get_by_placeholder("Email Address")
        )
        self.signup_btn = page.get_by_role("button", name="Signup")

        # Account Information Locators
        self.enter_account_info_heading = page.get_by_text("Enter Account Information")
        self.title_mr_radio = page.get_by_role("radio", name="Mr.")
        self.password_input = page.get_by_role("textbox", name="Password *")
        self.days_dropdown = page.locator("#days")
        self.months_dropdown = page.locator("#months")
        self.years_dropdown = page.locator("#years")
        self.newsletter_checkbox = page.get_by_role("checkbox", name="Sign up for our newsletter!")
        self.offers_checkbox = page.get_by_role("checkbox", name="Receive special offers from")

        # Address Information Locators (#city & #zipcode avoid merged-label bug)
        self.first_name_input = page.get_by_role("textbox", name="First name *")
        self.last_name_input = page.get_by_role("textbox", name="Last name *")
        self.company_input = page.get_by_role("textbox", name="Company", exact=True)
        self.address1_input = page.get_by_role("textbox", name="Address * (Street address, P.")
        self.address2_input = page.get_by_role("textbox", name="Address 2")
        self.country_dropdown = page.get_by_label("Country *")
        self.state_input = page.get_by_role("textbox", name="State *")
        self.city_input = page.locator("#city")
        self.zipcode_input = page.locator("#zipcode")
        self.mobile_number_input = page.get_by_role("textbox", name="Mobile Number *")
        self.create_account_btn = page.get_by_role("button", name="Create Account")

        # Account Created & Delete Cleanup Locators
        self.account_created_heading = page.get_by_text("Account Created!")
        self.continue_btn = page.get_by_role("link", name="Continue")
        self.delete_account_link = page.get_by_role("link", name="Delete Account")
        self.account_deleted_heading = page.get_by_text("Account Deleted!")

        # Login & Logout Locators
        self.login_heading = page.get_by_role("heading", name="Login to your account")
        self.login_email_input = (
            page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address")
        )
        self.login_password_input = page.get_by_role("textbox", name="Password")
        self.login_btn = page.get_by_role("button", name="Login")
        self.logout_link = page.get_by_role("link", name="Logout")

        # Existing email error message
        self.email_already_exists_error = page.get_by_text("Email Address already exist!")

    # Open Signup / Login page from header
    def go_to_signup_login(self):
        self.signup_login_link.click()

    # Enter Name & Email and click Signup
    def start_signup(self, name: str, email: str):
        self.signup_name_input.fill(name)
        self.signup_email_input.fill(email)
        self.signup_btn.click()

    # Fill Account Information section
    def fill_account_information(self, password: str, day: str, month: str, year: str):
        self.title_mr_radio.check()
        self.password_input.fill(password)
        self.days_dropdown.select_option(day)
        self.months_dropdown.select_option(month)
        self.years_dropdown.select_option(year)
        self.newsletter_checkbox.check()
        self.offers_checkbox.check()

    # Fill Address Information section and submit
    def fill_address_information(
        self,
        first_name: str,
        last_name: str,
        company: str,
        address1: str,
        address2: str,
        country: str,
        state: str,
        city: str,
        zipcode: str,
        mobile: str,
    ):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.company_input.fill(company)
        self.address1_input.fill(address1)
        self.address2_input.fill(address2)
        self.country_dropdown.select_option(country)
        self.state_input.fill(state)
        self.city_input.fill(city)
        self.zipcode_input.fill(zipcode)
        self.mobile_number_input.fill(mobile)
        self.create_account_btn.click()

    # Helper for dynamic 'Logged in as <username>' locator
    def get_logged_in_text(self, name: str):
        return self.page.get_by_text(f"Logged in as {name}")

    def click_continue(self):
        self.continue_btn.click()

    def delete_account(self):
        self.delete_account_link.click()

    # Login with email and password
    def login(self, email: str, password: str):
        self.login_email_input.fill(email)
        self.login_password_input.fill(password)
        self.login_btn.click()

    # Logout currently signed-in user
    def logout(self):
        self.logout_link.click()

    # Reusable helper to quickly register a fresh dummy user (for Login/Logout/Checkout tests)
    def register_dummy_user(self, name: str, email: str, password: str):
        self.go_to_signup_login()
        self.start_signup(name=name, email=email)
        self.fill_account_information(
            password=password,
            day="15",
            month="May",
            year="2003",
        )
        self.fill_address_information(
            first_name=name,
            last_name="QA",
            company="AutoShop QA",
            address1="123 MG Road",
            address2="Indiranagar",
            country="India",
            state="Karnataka",
            city="Bengaluru",
            zipcode="560038",
            mobile="9876543210",
        )
        self.click_continue()

    