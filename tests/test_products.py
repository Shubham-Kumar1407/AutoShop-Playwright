import pytest
import re
from pages.home_page import HomePage
from playwright.sync_api import Page, expect
from pages.products_page import ProductsPage


# TC 8: Verify All Products and Product Detail Page
def test_verify_all_products_and_detail_page(page: Page):

    # Arrange: Open home page, navigate to Products page, and verify heading & product list
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    home_page.navigate()
    expect(page).to_have_title("Automation Exercise")

    home_page.go_to_products()
    expect(page).to_have_url("https://automationexercise.com/products")
    expect(products_page.all_products_heading).to_be_visible()
    expect(products_page.product_cards.first).to_be_visible()

    # Act: Click 'View Product' on the first product
    products_page.open_first_product()

    # Assert: Verify Product Detail page URL and all 6 product details are visible
    expect(page).to_have_url(re.compile(r".*/product_details/\d+"))
    expect(products_page.product_name).to_be_visible()
    expect(products_page.product_category).to_be_visible()
    expect(products_page.product_price).to_be_visible()
    expect(products_page.product_availability).to_be_visible()
    expect(products_page.product_condition).to_be_visible()
    expect(products_page.product_brand).to_be_visible()

# TC 9: Search Product (Data-driven test with multiple search keywords)
@pytest.mark.parametrize("product_name", ["Top", "Dress", "Jeans"])
def test_search_products(page: Page, product_name: str):

    # Arrange: Create page object and open products page
    products_page = ProductsPage(page)
    products_page.navigate()

    # Act: Search for the given product keyword
    products_page.search_product(product_name)

    # Assert: Verify Searched Products heading and at least one product card is visible
    expect(products_page.searched_heading).to_be_visible()
    expect(products_page.product_cards.first).to_be_visible()

# TC 18: View Category Products
def test_view_category_products(page: Page):

    # Arrange: Open home page and verify Categories sidebar is visible
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    home_page.navigate()
    expect(products_page.category_heading).to_be_visible()

    # Act & Assert (Women -> Dress): Open Women Dress category and verify heading
    products_page.open_women_dress_category()
    expect(products_page.category_page_heading).to_have_text(
        re.compile(r"Women\s*-\s*Dress Products", re.IGNORECASE)
    )

    # Act & Assert (Men -> Jeans): Switch to Men Jeans category and verify heading
    products_page.open_men_jeans_category()
    expect(products_page.category_page_heading).to_have_text(
        re.compile(r"Men\s*-\s*Jeans Products", re.IGNORECASE)
    )

# TC 19: View & Cart Brand Products
def test_view_brand_products(page: Page):

    # Arrange: Open home page, go to Products page, and verify Brands sidebar is visible
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    home_page.navigate()
    home_page.go_to_products()
    expect(products_page.brands_heading).to_be_visible()

    # Act & Assert (Brand 1 - Polo): Select Polo and verify brand heading & products
    products_page.open_brand("Polo")
    expect(page).to_have_url("https://automationexercise.com/brand_products/Polo")
    expect(products_page.category_page_heading).to_have_text(
        re.compile(r"Brand\s*-\s*Polo Products", re.IGNORECASE)
    )
    expect(products_page.product_cards.first).to_be_visible()

    # Act & Assert (Brand 2 - Mast & Harbour): Switch brand and verify heading & products
    products_page.open_brand("Mast & Harbour")
    expect(page).to_have_url("https://automationexercise.com/brand_products/Mast%20&%20Harbour")
    expect(products_page.category_page_heading).to_have_text(
        re.compile(r"Brand\s*-\s*Mast & Harbour Products", re.IGNORECASE)
    )
    expect(products_page.product_cards.first).to_be_visible()

# TC 21: Add Review on Product
def test_add_review_on_product(page: Page):

    # Arrange: Open home page, go to Products page, and open first product
    home_page = HomePage(page)
    products_page = ProductsPage(page)
    home_page.navigate()
    home_page.go_to_products()
    expect(products_page.all_products_heading).to_be_visible()

    products_page.open_first_product()
    expect(products_page.write_review_heading).to_be_visible()

    # Act: Submit a product review
    products_page.submit_review(
        name="Shubham",
        email="shubham@example.com",
        review_text="Great quality product! Tested with Playwright."
    )

    # Assert: Verify review confirmation message
    expect(products_page.review_success_msg).to_be_visible()