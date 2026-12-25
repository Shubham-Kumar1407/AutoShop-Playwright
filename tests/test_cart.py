import re
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


# TC 12: Add Products in Cart
def test_add_products_in_cart(page: Page):

    # Arrange: Open home page and navigate to Products page
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)

    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")
    home_page.go_to_products()

    # Act: Hover and add your two chosen products (nth-child 29 & 27), then open Cart
    products_page.add_product_to_cart_by_nth(29)
    products_page.click_continue_shopping()

    products_page.add_product_to_cart_by_nth(27)
    products_page.click_view_cart()

    # Assert: Verify both products are in cart with valid price, quantity = 1, and total price
    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(cart_page.cart_rows).to_have_count(2)

    for i in range(2):
        expect(cart_page.get_row_price(i)).to_contain_text(re.compile(r"Rs\.\s*\d+"))
        expect(cart_page.get_row_quantity(i)).to_have_text("1")
        expect(cart_page.get_row_total(i)).to_contain_text(re.compile(r"Rs\.\s*\d+"))

# TC 13: Verify Product Quantity in Cart
def test_verify_product_quantity_in_cart(page: Page):

    # Arrange: Open home page and open the first product's detail page
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)

    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    products_page.open_first_product()
    expect(page).to_have_url(re.compile(r".*/product_details/\d+"))
    expect(products_page.product_name).to_be_visible()

    # Act: Change quantity to 4, add to cart, and open Cart
    products_page.add_product_with_quantity(4)
    products_page.click_view_cart()

    # Assert: Verify product is in cart with exact quantity 4
    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(cart_page.cart_rows).to_have_count(1)
    expect(cart_page.get_row_quantity(0)).to_have_text("4")

# TC 17: Remove Products From Cart
def test_remove_products_from_cart(page: Page):

    # Arrange: Open home page, add a product to cart, and navigate to Cart page
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)

    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")
    home_page.go_to_products()

    products_page.add_product_to_cart_by_nth(29)
    products_page.click_view_cart()

    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(cart_page.cart_rows).to_have_count(1)

    # Act: Click the 'X' button to remove the product from cart
    cart_page.remove_product_by_index(0)

    # Assert: Verify cart has no rows left and empty cart message is visible
    expect(cart_page.cart_rows).to_have_count(0)
    expect(cart_page.empty_cart_msg).to_be_visible()

# TC 22: Add to Cart from Recommended Items
def test_add_to_cart_from_recommended_items(page: Page):

    # Arrange: Open home page and scroll to Recommended Items section
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)

    home_page.navigate()
    home_page.recommended_items_heading.scroll_into_view_if_needed()
    expect(home_page.recommended_items_heading).to_be_visible()

    # Act: Add first visible recommended product to cart and open Cart
    home_page.add_first_recommended_product_to_cart()
    products_page.click_view_cart()

    # Assert: Verify product is displayed in the cart
    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(cart_page.cart_rows).to_have_count(1)
    expect(cart_page.cart_rows.first).to_be_visible()