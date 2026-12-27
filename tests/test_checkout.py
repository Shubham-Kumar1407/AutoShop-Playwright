from pathlib import Path
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.signup_page import SignupPage
from pages.checkout_page import CheckoutPage


# TC 24: Download Invoice after purchase order (Existing User + Specific 2 Products)
def test_download_invoice_after_purchase_order(page: Page, tmp_path: Path):

    # Apne existing account details aur wahi 2 exact product names yahan daalein
    username = "Shubham Kumar"
    existing_email = "autoshop_test123@testmail.com"
    password = "autoshop_test123"
    product_1 = "Pure Cotton Neon Green Tshirt"
    product_2 = "Regular Fit Straight Jeans"

    home_page = HomePage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)
    signup_page = SignupPage(page)
    checkout_page = CheckoutPage(page)

    # Step 1-2: Open home page and login with existing account
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    signup_page.go_to_signup_login()
    expect(signup_page.login_heading).to_be_visible()
    signup_page.login(email=existing_email, password=password)
    expect(signup_page.get_logged_in_text(username)).to_be_visible()

    # Step 3-4: Search and add your exact 2 products to cart
    home_page.go_to_products()

    products_page.search_product(product_1)
    products_page.add_product_to_cart_by_index(0)
    products_page.click_continue_shopping()

    products_page.search_product(product_2)
    products_page.add_product_to_cart_by_index(0)
    products_page.click_view_cart()

    # Assert: Confirm Cart URL and both products are present
    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(cart_page.cart_rows).to_have_count(2)

    # Step 5-6: Proceed to checkout, verify Address & Order sections, and place order
    cart_page.proceed_to_checkout()
    expect(checkout_page.address_details_heading).to_be_visible()
    expect(checkout_page.billing_address_section).to_be_visible()
    expect(checkout_page.review_order_heading).to_be_visible()
    checkout_page.enter_comment_and_place_order("Please deliver between 10 AM and 6 PM.")

    # Step 7-8: Fill payment details and confirm order
    expect(checkout_page.payment_heading).to_be_visible()
    checkout_page.fill_payment_and_confirm(
        name="Shubham QA",
        card_number="4111111111111111",
        cvc="311",
        expiry_month="12",
        expiry_year="2028",
    )
    expect(checkout_page.order_placed_heading).to_be_visible()

    # Step 9: Download invoice and verify file exists & is non-empty
    invoice_file = checkout_page.download_invoice(save_dir=tmp_path)
    assert invoice_file.exists(), "Invoice file was not downloaded"
    assert invoice_file.stat().st_size > 0, "Downloaded invoice file is empty"
    print(f"\nDownloaded Invoice: {invoice_file.name} ({invoice_file.stat().st_size} bytes)")

    # Step 10: Continue (existing account safe rahega, delete nahi hoga)
    checkout_page.click_continue()