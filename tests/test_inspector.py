from playwright.sync_api import Page

def test_explores_site(page: Page):
    page.goto("https://automationexercise.com/")
    page.pause()