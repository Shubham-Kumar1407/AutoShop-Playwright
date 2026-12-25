from playwright.sync_api import Page, expect
from pages.home_page import HomePage


# TC 7: Verify Test Cases Page
def test_verify_test_cases_page(page: Page):

    # Arrange: Create page object, open home page, and verify title
    home_page = HomePage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    # Act: Click on Test Cases link in header
    home_page.go_to_test_cases()

    # Assert: Verify Test Cases page URL and heading are visible
    expect(page).to_have_url("https://automationexercise.com/test_cases")
    expect(page.get_by_role("heading", name="Test Cases", exact=True)).to_be_visible()