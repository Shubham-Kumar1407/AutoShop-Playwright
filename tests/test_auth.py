import time
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.signup_page import SignupPage


# TC 1: Register User
def test_register_user(page: Page):

    # Arrange: Generate a unique dummy email so it never clashes with any existing account
    username = "ShubhamTest"
    unique_email = f"shubham_test_{int(time.time())}@example.com"

    home_page = HomePage(page)
    signup_page = SignupPage(page)

    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    # Act & Assert: Open Signup / Login and start registration
    signup_page.go_to_signup_login()
    expect(signup_page.new_user_signup_heading).to_be_visible()

    signup_page.start_signup(name=username, email=unique_email)
    expect(signup_page.enter_account_info_heading).to_be_visible()

    # Act & Assert: Fill account & address details and create account
    signup_page.fill_account_information(
        password="TestPassword@123",
        day="15",
        month="May",
        year="1999",
    )
    signup_page.fill_address_information(
        first_name="Shubham",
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

    expect(signup_page.account_created_heading).to_be_visible()
    signup_page.click_continue()

    # Assert: Verify user is logged in
    expect(signup_page.get_logged_in_text(username)).to_be_visible()

    # Act & Assert: Delete the temporary test account
    signup_page.delete_account()
    expect(signup_page.account_deleted_heading).to_be_visible()
    signup_page.click_continue()

# TC 2: Login User with Correct Email and Password
def test_login_user_with_correct_credentials(page: Page):

    # Arrange: Create a fresh temporary account and log out so test stays independent & safe
    username = "ShubhamLogin"
    unique_email = f"shubham_login_{int(time.time())}@example.com"
    password = "TestPassword@123"

    home_page = HomePage(page)
    signup_page = SignupPage(page)

    home_page.navigate()
    signup_page.register_dummy_user(name=username, email=unique_email, password=password)
    signup_page.logout()

    # Act: Navigate to home page, open Signup / Login, and login with valid credentials
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    signup_page.go_to_signup_login()
    expect(signup_page.login_heading).to_be_visible()

    signup_page.login(email=unique_email, password=password)

    # Assert: Verify user is logged in, then delete the temporary account
    expect(signup_page.get_logged_in_text(username)).to_be_visible()

    signup_page.delete_account()
    expect(signup_page.account_deleted_heading).to_be_visible()

# TC 5: Register User with existing email
def test_register_user_with_existing_email(page: Page):

    # Arrange: Create a fresh temporary account and log out so the email definitely exists
    username = "ShubhamExisting"
    existing_email = f"shubham_existing_{int(time.time())}@example.com"
    password = "TestPassword@123"

    home_page = HomePage(page)
    signup_page = SignupPage(page)

    home_page.navigate()
    signup_page.register_dummy_user(name=username, email=existing_email, password=password)
    signup_page.logout()

    # Act: Navigate to home page, open Signup / Login, and try signing up with the same email
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    signup_page.go_to_signup_login()
    expect(signup_page.new_user_signup_heading).to_be_visible()

    signup_page.start_signup(name=username, email=existing_email)

    # Assert: Verify 'Email Address already exist!' error message is visible
    expect(signup_page.email_already_exists_error).to_be_visible()

    # Cleanup: Log back in and delete the temporary account
    signup_page.login(email=existing_email, password=password)
    signup_page.delete_account()
    expect(signup_page.account_deleted_heading).to_be_visible()