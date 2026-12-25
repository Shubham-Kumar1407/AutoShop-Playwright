from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


# TC 3: Login User with incorrect email and password (Negative Test Case)
def test_invalid_login(page: Page):

    # Arrange: Create page object and open login page
    login_page = LoginPage(page)
    login_page.navigate()

    # Act: Perform login with invalid credentials
    login_page.login("wrong@test.com", "wrongpass")

    # Assert: Verify invalid login error message
    expect(login_page.error_msg).to_be_visible()