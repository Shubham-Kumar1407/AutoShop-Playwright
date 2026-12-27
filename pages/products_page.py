from playwright.sync_api import Page


class ProductsPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.search_input = page.get_by_role("textbox", name="Search Product")
        self.search_btn = page.locator("#submit_search")
        self.searched_heading = page.get_by_role("heading", name="Searched Products")
        self.product_cards = page.locator(".product-image-wrapper")

        # All Products & Product Detail Locators
        self.all_products_heading = page.get_by_role("heading", name="All Products")
        self.view_product_links = page.get_by_role("link", name="View Product")

        # Scoped to .product-information so sidebar items don't conflict
        self.product_info = page.locator(".product-information")
        self.product_name = self.product_info.locator("h2")
        self.product_category = self.product_info.locator("p", has_text="Category:")
        self.product_price = self.product_info.get_by_text("Rs.")
        self.product_availability = self.product_info.locator("p", has_text="Availability:")
        self.product_condition = self.product_info.locator("p", has_text="Condition:")
        self.product_brand = self.product_info.locator("p", has_text="Brand:")

        # Left Sidebar Category Locators (exact=True prevents "Men" from matching "Women")
        self.category_heading = page.locator(".left-sidebar").get_by_role("heading", name="Category")
        self.women_category = page.locator("#accordian a[href='#Women']")
        self.women_dress_link = page.locator("#Women").get_by_role("link", name="Dress", exact=True)
        self.men_category = page.locator("#accordian a[href='#Men']")
        self.men_jeans_link = page.locator("#Men").get_by_role("link", name="Jeans", exact=True)
        self.category_page_heading = page.locator("h2.title.text-center")

        # Left Sidebar Brands Locators
        self.brands_heading = page.locator(".brands_products").get_by_role("heading", name="Brands")
        self.brands_list = page.locator(".brands-name")

        # Product Review Locators
        self.write_review_heading = page.get_by_role("link", name="Write Your Review")
        self.review_name_input = page.get_by_role("textbox", name="Your Name")
        self.review_email_input = page.get_by_role("textbox", name="Email Address", exact=True)
        self.review_text_input = page.get_by_role("textbox", name="Add Review Here!")
        self.review_submit_btn = page.get_by_role("button", name="Submit")
        self.review_success_msg = page.get_by_text("Thank you for your review.")

        # Cart Modal Locators (after clicking Add to cart)
        self.continue_shopping_btn = page.get_by_role("button", name="Continue Shopping")
        self.view_cart_link = page.get_by_role("link", name="View Cart")

        # Product Detail Quantity & Add to Cart Locators
        self.quantity_input = page.locator("#quantity")
        self.detail_add_to_cart_btn = self.product_info.get_by_role("button", name="Add to cart")

    # Navigation Method
    def navigate(self):
        self.page.goto("/products")

    # Reusable Search Method
    def search_product(self, product_name: str):
        self.search_input.fill(product_name)
        self.search_btn.click()

    # Open the first product's detail page
    def open_first_product(self):
        self.view_product_links.first.click()

    # Open Women -> Dress category
    def open_women_dress_category(self):
        self.women_category.click()
        self.women_dress_link.click()

    # Open Men -> Jeans category
    def open_men_jeans_category(self):
        self.men_category.click()
        self.men_jeans_link.click()

    # Click any brand from the left sidebar
    def open_brand(self, brand_name: str):
        self.brands_list.get_by_role("link", name=brand_name).click()

    # Fill and submit a product review
    def submit_review(self, name: str, email: str, review_text: str):
        self.review_name_input.fill(name)
        self.review_email_input.fill(email)
        self.review_text_input.fill(review_text)
        self.review_submit_btn.click()

    # Scroll to product, hover to trigger overlay, and click 'Add to cart'
    def add_product_to_cart_by_nth(self, nth_child: int):
        single_product = self.page.locator(
            f".features_items > div:nth-child({nth_child}) .single-products"
        )
        single_product.scroll_into_view_if_needed()
        single_product.hover()
        single_product.locator(".productinfo a.add-to-cart").dispatch_event("click")

    def click_continue_shopping(self):
        self.continue_shopping_btn.click()

    def click_view_cart(self):
        self.view_cart_link.click()

    # Set product quantity on the Product Detail page and click 'Add to cart'
    def add_product_with_quantity(self, quantity: int):
        self.quantity_input.fill(str(quantity))
        self.detail_add_to_cart_btn.click()

    # Reliable add-to-cart by 0-based product index (headings/modals/ads ignore karta hai)
    def add_product_to_cart_by_index(self, index: int = 0):
        single_product = self.page.locator(".features_items .single-products").nth(index)
        single_product.scroll_into_view_if_needed()
        single_product.hover()
        single_product.locator(".productinfo a.add-to-cart").dispatch_event("click")

        

