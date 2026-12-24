from playwright.sync_api import expect
from utils.screenshot_helper import take_screenshot


def test_user_is_logged_in(logged_in_page, test_data):
    logged_in_page.goto("/")
    expect(logged_in_page.get_by_text(f"Logged in as {test_data['user']['name']}")).to_be_visible()

    take_screenshot(logged_in_page, "logged_in_home")