from playwright.sync_api import Page


class ContactPage:
    # Constructor
    def __init__(self, page: Page):
        self.page = page

        # Contact Form Locators
        self.get_in_touch_heading = page.get_by_role("heading", name="Get In Touch")
        self.name_input = page.get_by_role("textbox", name="Name")
        self.email_input = page.get_by_role("textbox", name="Email", exact=True)
        self.subject_input = page.get_by_role("textbox", name="Subject")
        self.message_input = page.get_by_role("textbox", name="Your Message Here")
        self.upload_file_input = page.get_by_role("button", name="Choose File")
        self.submit_btn = page.get_by_role("button", name="Submit")

        # Post-Submit Locators (scoped to #contact-page to avoid header Home link conflict)
        self.success_msg = page.locator("#contact-page").get_by_text("Success! Your details have")
        self.home_btn = page.locator("#contact-page").get_by_role("link", name="Home")

    # Fill contact form, upload a file, and accept browser confirmation dialog on submit
    def submit_contact_form(self, name: str, email: str, subject: str, message: str, file_path: str):
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.subject_input.fill(subject)
        self.message_input.fill(message)
        self.upload_file_input.set_input_files(file_path)

        # Register dialog handler before clicking Submit so "Press OK" popup gets accepted
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.submit_btn.click()

    # Click green Home button after successful submission
    def click_home(self):
        self.home_btn.click()