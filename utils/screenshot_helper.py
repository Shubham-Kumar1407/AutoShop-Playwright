from pathlib import Path
from playwright.sync_api import Page


# Reusable helper: checkpoints ka full-page screenshot screenshots/ folder mein save karta hai
def take_screenshot(page: Page, name: str):
    Path("screenshots").mkdir(exist_ok=True)
    page.screenshot(path=f"screenshots/{name}.png", full_page=True)