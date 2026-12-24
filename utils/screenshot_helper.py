from playwright.sync_api import Page

def take_screenshot(page: Page, name: str):
    page.screenshot(path=f"screenshots/{name}.png", full_page=True)