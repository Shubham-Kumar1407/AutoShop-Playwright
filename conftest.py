import pytest
from utils.data_loader import load_json
from pathlib import Path
from playwright.sync_api import Browser, expect
from utils.data_loader import load_json

AUTH_FILE = Path("auth.json")

# fixture - python function hota hai jo test cases ko required resources, data ya setup provide krta hai
@pytest.fixture(scope="session")
def test_data():
    return load_json("test_data.json")

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, test_data):
    return {
        **browser_context_args,
        "base_url": test_data["base_url"],
        "viewport": {"width": 1280, "height": 720},
    }

# We have 2 types of login in this project(We can't set out login data globally beacuse if we need to test invalid password then it will also logged in)
# 1. Reusable login session - we do not need to login every time to test our test case(it will save authentication state and use in every test)
# 2. login session - here we use normal page fixture so user will be automatic logged out

# Reusable login session
@pytest.fixture(scope="session")
def auth_state(browser: Browser, browser_context_args, test_data):
    if not AUTH_FILE.exists():
        context = browser.new_context(**browser_context_args)
        page = context.new_page()
        page.goto("/login")

        user = test_data["user"]
        page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill(user["email"])
        page.get_by_role("textbox", name="Password").fill(user["password"])
        page.get_by_role("button", name="Login").click()

        expect(page.get_by_text(f"Logged in as {user['name']}")).to_be_visible()
        context.storage_state(path=str(AUTH_FILE))
        context.close()

    return str(AUTH_FILE)

# This will provide logged-in page for actual test cases
@pytest.fixture(scope="function")
def logged_in_page(browser: Browser, browser_context_args, auth_state):
    context = browser.new_context(**browser_context_args, storage_state=auth_state)
    page = context.new_page()
    yield page
    context.close()