import re
from pathlib import Path
import pytest
from playwright.sync_api import Browser, expect, Playwright
from utils.data_loader import load_json

# Auth session file path and Google ad domains regex pattern
AUTH_FILE = Path("auth.json")
AD_DOMAINS = re.compile(r"(googlesyndication|doubleclick|googleadservices|adservice)")
pytest_plugins = ["utils.report_generator"]


# Fixture: Python function jo test cases ko required data, resources ya setup provide karta hai
@pytest.fixture(scope="session")
def test_data():
    return load_json("test_data.json")


# Global browser configuration (base_url aur screen size sab tests mein apply hoga)
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, test_data):
    return {
        **browser_context_args,
        "base_url": test_data["base_url"],
        "viewport": {"width": 1280, "height": 720},
    }


# Is project mein 2 tarah ke browser sessions use hote hain:
# 1. logged_in_page: Reusable login session (auth.json se direct logged-in khulta hai)
# 2. page: Normal logged-out session (invalid login, register jaise tests ke liye)
# (Login state globally set nahi karte, warna negative login tests bhi logged-in khulenge)


# Reusable login session: poori test run mein sirf 1 baar login karke auth.json save karega
@pytest.fixture(scope="session")
def auth_state(browser: Browser, browser_context_args, test_data):
    if not AUTH_FILE.exists():
        context = browser.new_context(**browser_context_args)
        try:
            page = context.new_page()
            page.route(AD_DOMAINS, lambda route: route.abort())
            page.goto("/login")

            user = test_data["user"]
            page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill(user["email"])
            page.get_by_role("textbox", name="Password").fill(user["password"])
            page.get_by_role("button", name="Login").click()

            expect(page.get_by_text(f"Logged in as {user['name']}")).to_be_visible()
            context.storage_state(path=str(AUTH_FILE))
        finally:
            context.close()

    return str(AUTH_FILE)


# Logged-in page fixture: auth.json load karke fresh tab deta hai aur ads block karta hai
@pytest.fixture(scope="function")
def logged_in_page(browser: Browser, browser_context_args, auth_state):
    context = browser.new_context(**browser_context_args, storage_state=auth_state)
    page = context.new_page()
    page.route(AD_DOMAINS, lambda route: route.abort())
    yield page
    context.close()


# Normal logged-out page fixture: har test mein third-party Google Ads block karega
@pytest.fixture
def page(page):
    page.route(AD_DOMAINS, lambda route: route.abort())
    return page

# Har passing test ke end mein sirf visible screen (1280x720) ka screenshot save karega
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.passed:
        active_page = item.funcargs.get("page") or item.funcargs.get("logged_in_page")
        if active_page and not active_page.is_closed():
            try:
                screenshots_dir = Path("screenshots")
                screenshots_dir.mkdir(exist_ok=True)
                active_page.screenshot(
                    path=str(screenshots_dir / f"{item.name}.png"),
                    full_page=False,
                )
            except Exception as exc:
                print(f"\n[Warning] Screenshot skipped for {item.name}: {exc}")

# Reusable API Request Context
@pytest.fixture(scope="session")
def api_context(playwright: Playwright, test_data):
    request_context = playwright.request.new_context(
        base_url=test_data["base_url"]
    )
    yield request_context
    request_context.dispose()