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

# TC 10: Verify Subscription in Home Page
def test_subscription_in_home_page(page: Page):

    # Arrange: Open home page and verify title
    home_page = HomePage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    # Act: Scroll down to footer, verify Subscription heading, and submit email
    home_page.scroll_to_subscription()
    expect(home_page.subscription_heading).to_be_visible()
    home_page.subscribe("test_subscribe@example.com")

    # Assert: Verify subscription success message is visible
    expect(home_page.subscription_success_msg).to_be_visible()

# TC 11: Verify Subscription in Cart Page
def test_subscription_in_cart_page(page: Page):

    # Arrange: Open home page and navigate to Cart page
    home_page = HomePage(page)
    home_page.navigate()
    home_page.go_to_cart()
    expect(page).to_have_url("https://automationexercise.com/view_cart")

    # Act: Scroll down to footer, verify Subscription heading, and submit email
    home_page.scroll_to_subscription()
    expect(home_page.subscription_heading).to_be_visible()
    home_page.subscribe("cart_subscribe@example.com")

    # Assert: Verify subscription success message is visible on Cart page
    expect(home_page.subscription_success_msg).to_be_visible()

# TC 25: Verify Scroll Up using 'Arrow' button and Scroll Down functionality
def test_scroll_up_using_arrow_button(page: Page):

    # Arrange: Open home page and verify title
    home_page = HomePage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    # Act: Scroll down to footer, verify Subscription heading, then click Scroll Up arrow
    home_page.scroll_to_subscription()
    expect(home_page.subscription_heading).to_be_visible()
    home_page.click_scroll_up_arrow()

    # Assert: Verify page scrolled back up and hero heading is visible in viewport
    expect(home_page.hero_heading).to_be_in_viewport()

# TC 26: Verify Scroll Up without 'Arrow' button and Scroll Down functionality
def test_scroll_up_without_arrow_button(page: Page):

    # Arrange: Open home page and verify title
    home_page = HomePage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    # Act: Scroll down to footer, verify Subscription heading, then scroll back to top
    home_page.scroll_to_subscription()
    expect(home_page.subscription_heading).to_be_visible()
    home_page.scroll_to_top()

    # Assert: Verify page scrolled back up and hero heading is visible in viewport
    expect(home_page.hero_heading).to_be_in_viewport()