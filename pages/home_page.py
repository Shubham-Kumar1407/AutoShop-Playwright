from playwright.sync_api import Page


class HomePage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Header Navigation Locators (scoped to #header to avoid strict mode errors)
        self.signup_login_link = page.locator("#header").get_by_role("link", name="Signup / Login")
        self.products_link = page.locator("#header").get_by_role("link", name="Products")
        self.test_cases_link = page.locator("#header").get_by_role("link", name="Test Cases")
        self.cart_link = page.locator("#header").get_by_role("link", name="Cart")
        self.contact_us_link = page.locator("#header").get_by_role("link", name="Contact us")

        # Footer Subscription Locators
        self.subscription_heading = page.get_by_role("heading", name="Subscription")
        self.subscription_email_input = page.get_by_placeholder("Your email address")
        self.subscription_btn = page.locator("#subscribe")
        self.subscription_success_msg = page.get_by_text("You have been successfully subscribed!")

        # Scroll & Hero Section Locators (.item.active avoids strict mode error across 3 slider items)
        self.scroll_up_arrow = page.locator("#scrollUp")
        self.hero_heading = page.locator(".item.active").get_by_role("heading", name="Full-Fledged practice website")

        # Recommended Items Section Locators
        self.recommended_items_heading = page.locator(".recommended_items").get_by_role(
            "heading", name="recommended items"
        )
        self.recommended_add_to_cart_btn = page.locator(
            "#recommended-item-carousel .item.active .add-to-cart"
        ).first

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

    def go_to_cart(self):
        self.cart_link.click()

    def go_to_contact_us(self):
        self.contact_us_link.click()

    # Scroll to footer and subscribe with email
    def scroll_to_subscription(self):
        self.subscription_heading.scroll_into_view_if_needed()

    def subscribe(self, email: str):
        self.subscription_email_input.fill(email)
        self.subscription_btn.click()

    # Click bottom-right scroll up arrow button
    def click_scroll_up_arrow(self):
        self.scroll_up_arrow.click()

    # Scroll back to top of the page without using the arrow button
    def scroll_to_top(self):
        self.hero_heading.scroll_into_view_if_needed()

    # Scroll to Recommended Items and add the first visible recommended product to cart
    def add_first_recommended_product_to_cart(self):
        self.recommended_items_heading.scroll_into_view_if_needed()
        self.recommended_add_to_cart_btn.dispatch_event("click")