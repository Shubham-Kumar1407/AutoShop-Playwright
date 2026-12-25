import pytest
from playwright.sync_api import Page, expect
from pages.products_page import ProductsPage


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