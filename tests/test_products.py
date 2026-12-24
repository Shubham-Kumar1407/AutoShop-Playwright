import pytest
from playwright.sync_api import Page, expect
from pages.products_page import ProductsPage

@pytest.mark.parametrize("product_name", ["Top", "Dress", "Jeans"])
def test_search_products(page: Page, product_name: str):

    # Arrange
    products_page = ProductsPage(page)
    products_page.navigate()

    # Act
    products_page.search_product(product_name)

    # Assert
    expect(products_page.searched_heading).to_be_visible()
    expect(products_page.product_cards.first).to_be_visible()
