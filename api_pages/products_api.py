from playwright.sync_api import APIRequestContext


class ProductsAPI:
    def __init__(self, api_context: APIRequestContext):
        self.api_context = api_context

    # API 1: GET All Products List
    def get_all_products(self):
        return self.api_context.get("/api/productsList")

    # API 2: POST To All Products List (Not Supported)
    def post_to_all_products(self):
        return self.api_context.post("/api/productsList")

    # API 3: GET All Brands List
    def get_all_brands(self):
        return self.api_context.get("/api/brandsList")

    # API 4: PUT To All Brands List (Not Supported)
    def put_to_all_brands(self):
        return self.api_context.put("/api/brandsList")

    # API 5: POST To Search Product
    def search_product(self, product_name: str):
        return self.api_context.post(
            "/api/searchProduct",
            form={"search_product": product_name},
        )

    # API 6: POST To Search Product without search_product parameter
    def search_product_without_param(self):
        return self.api_context.post("/api/searchProduct")