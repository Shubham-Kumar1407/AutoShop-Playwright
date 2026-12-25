from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.contact_page import ContactPage


# TC 6: Contact Us Form (File Upload + Alert Dialog Handling)
def test_contact_us_form(page: Page):

    # Arrange: Open home page, navigate to Contact Us, and verify 'Get In Touch' heading
    home_page = HomePage(page)
    contact_page = ContactPage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    home_page.go_to_contact_us()
    expect(contact_page.get_in_touch_heading).to_be_visible()

    # Act: Fill form with details, upload file, and submit (accepts browser OK dialog)
    contact_page.submit_contact_form(
        name="Shubham",
        email="shubham@example.com",
        subject="Urgent Leave Request",
        message="Gangadhar Sir, please give us one week leave! All Playwright tests are passing.",
        file_path="data/test_data.json"
    )

    # Assert: Verify success message, click Home button, and confirm navigation back to Home page
    expect(contact_page.success_msg).to_be_visible()
    contact_page.click_home()
    expect(page).to_have_url("https://automationexercise.com/")