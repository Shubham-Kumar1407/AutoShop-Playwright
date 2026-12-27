from pathlib import Path
from playwright.sync_api import Page


class CheckoutPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Checkout Page Locators
        self.address_details_heading = page.get_by_role("heading", name="Address Details")
        self.billing_address_section = page.get_by_text("Your billing address")
        self.review_order_heading = page.get_by_role("heading", name="Review Your Order")
        self.comment_textarea = page.locator('textarea[name="message"]')
        self.place_order_btn = page.get_by_role("link", name="Place Order")

        # Payment Page Locators
        self.payment_heading = page.get_by_role("heading", name="Payment")
        self.name_on_card_input = page.locator('input[name="name_on_card"]')
        self.card_number_input = page.locator('input[name="card_number"]')
        self.cvc_input = page.get_by_role("textbox", name="ex.")
        self.expiry_month_input = page.get_by_role("textbox", name="MM")
        self.expiry_year_input = page.get_by_role("textbox", name="YYYY")
        self.pay_and_confirm_btn = page.get_by_role("button", name="Pay and Confirm Order")

        # Order Confirmation Page Locators
        self.order_placed_heading = page.get_by_role("heading", name="Order Placed!")
        self.download_invoice_btn = page.get_by_role("link", name="Download Invoice")
        self.continue_btn = page.get_by_role("link", name="Continue")

    def enter_comment_and_place_order(self, comment: str):
        self.comment_textarea.fill(comment)
        self.place_order_btn.click()

    def fill_payment_and_confirm(
        self,
        name: str,
        card_number: str,
        cvc: str,
        expiry_month: str,
        expiry_year: str,
    ):
        self.name_on_card_input.fill(name)
        self.card_number_input.fill(card_number)
        self.cvc_input.fill(cvc)
        self.expiry_month_input.fill(expiry_month)
        self.expiry_year_input.fill(expiry_year)
        self.pay_and_confirm_btn.click()

    # Click 'Download Invoice', wait for download event, and save to given path
    def download_invoice(self, save_dir: Path) -> Path:
        with self.page.expect_download() as download_info:
            self.download_invoice_btn.click()
        download = download_info.value
        file_path = save_dir / download.suggested_filename
        download.save_as(file_path)
        return file_path

    def click_continue(self):
        self.continue_btn.click()