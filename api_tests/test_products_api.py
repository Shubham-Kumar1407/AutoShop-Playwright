from playwright.sync_api import APIRequestContext
from api_pages.products_api import ProductsAPI


# API 1: Get All Products List
def test_get_all_products_list(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)

    # Act
    response = products_api.get_all_products()

    # Assert
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 200

    products = body["products"]
    assert len(products) > 0

    # Report mein total count aur saare products ki clean list print karein
    print(f"\nTotal Products Found: {len(products)}")
    for item in products:
        print(f"ID: {item['id']} | Name: {item['name']} | Price: {item['price']} | Brand: {item['brand']}")

# API 2: POST To All Products List
def test_post_to_all_products_list(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)

    # Act
    response = products_api.post_to_all_products()

    # Assert: HTTP status 200 hota hai, lekin actual error JSON body ke andar aata hai
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

    print(f"\nResponse Body: {body}")

# API 3: Get All Brands List
def test_get_all_brands_list(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)

    # Act
    response = products_api.get_all_brands()

    # Assert
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 200
    assert "brands" in body

    brands = body["brands"]
    assert len(brands) > 0

    # Report mein total count aur saare brands ki clean list print karein
    print(f"\nTotal Brands Found: {len(brands)}")
    for item in brands:
        print(f"ID: {item['id']} | Brand: {item['brand']}")

# API 4: PUT To All Brands List
def test_put_to_all_brands_list(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)

    # Act
    response = products_api.put_to_all_brands()

    # Assert: HTTP status 200, actual error JSON body ke responseCode mein
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

    print(f"\nResponse Body: {body}")

# API 5: POST To Search Product
def test_search_product(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)
    search_term = "top"

    # Act
    response = products_api.search_product(search_term)

    # Assert
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 200
    assert "products" in body

    products = body["products"]
    assert len(products) > 0

    # Report mein searched products print karein
    print(f"\nSearch Term: '{search_term}' | Total Found: {len(products)}")
    for item in products:
        print(f"ID: {item['id']} | Name: {item['name']} | Price: {item['price']}")

# API 6: POST To Search Product without search_product parameter
def test_search_product_without_param(api_context: APIRequestContext):
    products_api = ProductsAPI(api_context)

    # Act
    response = products_api.search_product_without_param()

    # Assert: HTTP status 200, actual error JSON body ke responseCode mein
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, search_product parameter is missing in POST request."

    print(f"\nResponse Body: {body}")