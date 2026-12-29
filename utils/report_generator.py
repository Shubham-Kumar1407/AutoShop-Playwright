from datetime import datetime
from pathlib import Path
import html
import re

# (Module Name, Priority, Description, (test files...))
MODULE_GROUPS = [
    (
        "Authentication",
        "High",
        "Check whether users can register and log in, and whether proper errors show for existing or invalid details",
        ("test_auth.py", "test_login.py"),
    ),
    (
        "Products",
        "High",
        "Check whether product listing, details, search, category navigation and reviews work properly",
        ("test_products.py",),
    ),
    (
        "Shopping Cart",
        "High",
        "Check adding, quantity verification and removing products in the shopping cart",
        ("test_cart.py",),
    ),
    (
        "Checkout",
        "High",
        "Check whether a logged-in user can complete checkout and download the order invoice",
        ("test_checkout.py",),
    ),
    (
        "Contact Us",
        "Medium",
        "Check whether users can fill and submit the Contact Us form successfully",
        ("test_contact.py",),
    ),
    (
        "Home Page",
        "Medium",
        "Check home page navigation, subscription and scroll-up controls",
        ("test_home.py",),
    ),
    (
        "API Tests (Auth & Products)",
        "High",
        "Check authentication and product REST API endpoints and their expected responses",
        ("test_auth_api.py", "test_products_api.py"),
    ),
]

FILE_TO_META = {
    fname: (mod, prio, desc)
    for mod, prio, desc, files in MODULE_GROUPS
    for fname in files
}

_TEST_RESULTS = {}


def _clean_name(nodeid: str) -> str:
    raw = nodeid.split("::")[-1]
    raw = re.sub(r"\[chromium\]", "", raw)
    raw = re.sub(r"\[chromium-([^\]]+)\]", r" (\1)", raw)
    return raw.removeprefix("test_").replace("_", " ").strip().capitalize() or nodeid


def pytest_runtest_logreport(report):
    if report.when == "call" and report.outcome in ("passed", "failed", "skipped"):
        _TEST_RESULTS[report.nodeid] = report.outcome
    elif report.when == "setup" and report.outcome in ("failed", "skipped"):
        _TEST_RESULTS[report.nodeid] = report.outcome


def pytest_sessionfinish(session, exitstatus):
    if not _TEST_RESULTS:
        return

    grouped = {}
    for nodeid, outcome in _TEST_RESULTS.items():
        fname = Path(nodeid.split("::")[0]).name
        mod, prio, desc = FILE_TO_META.get(
            fname,
            (fname.removeprefix("test_").removesuffix(".py").replace("_", " ").title(), "Medium", f"Automated tests for {fname}"),
        )
        entry = grouped.setdefault(mod, {"priority": prio, "description": desc, "scenarios": [], "passed": 0, "failed": 0})
        entry["scenarios"].append(_clean_name(nodeid))
        if outcome == "passed":
            entry["passed"] += 1
        elif outcome == "failed":
            entry["failed"] += 1

    rows = []
    for idx, (mod, data) in enumerate(grouped.items(), start=1):
        count = len(data["scenarios"])
        status = (
            f'<span class="fail">{data["passed"]}/{count} Passed ({data["failed"]} Failed)</span>'
            if data["failed"]
            else f'<span class="pass">{data["passed"]}/{count} Passed</span>'
        )
        rows.append(
            f"<tr>"
            f"<td>TS_{idx:03d}</td>"
            f"<td>{html.escape(mod)}</td>"
            f"<td>{html.escape(', '.join(data['scenarios']))}</td>"
            f"<td>{html.escape(data['description'])}</td>"
            f"<td>{html.escape(data['priority'])}</td>"
            f"<td>{count}</td>"
            f"<td>{status}</td>"
            f"</tr>"
        )

    total = len(_TEST_RESULTS)
    passed = sum(v == "passed" for v in _TEST_RESULTS.values())
    failed = sum(v == "failed" for v in _TEST_RESULTS.values())

    report_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AutoShop-Playwright - Test Scenarios Report</title>
<style>
    body {{ font-family: "Times New Roman", Times, serif; font-size: 12pt; margin: 24px; color: #000; }}
    h2 {{ text-align: center; margin-bottom: 6px; color: #203764; }}
    .meta {{ text-align: center; margin-bottom: 18px; font-size: 11pt; color: #333; }}
    table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
    th, td {{ border: 1px solid #bfbfbf; padding: 10px 8px; text-align: center; vertical-align: middle; word-wrap: break-word; }}
    th {{ background-color: #203764; color: #fff; font-weight: bold; }}
    tr:nth-child(even) {{ background-color: #f9fafc; }}
    .pass {{ color: #1e7e34; font-weight: bold; }}
    .fail {{ color: #c82333; font-weight: bold; }}
</style>
</head>
<body>
    <h2>AutoShop-Playwright — Test Scenarios Execution Report</h2>
    <div class="meta">
        Generated: {datetime.now().strftime("%d-%b-%Y %I:%M %p")} &nbsp;|&nbsp;
        Total: <b>{total}</b> &nbsp;|&nbsp;
        <span class="pass">Passed: {passed}</span> &nbsp;|&nbsp;
        <span class="fail">Failed: {failed}</span>
    </div>
    <table>
        <thead>
            <tr>
                <th style="width: 9%;">Scenario ID</th>
                <th style="width: 13%;">Module</th>
                <th style="width: 32%;">Test Scenario</th>
                <th style="width: 22%;">Description</th>
                <th style="width: 8%;">Priority</th>
                <th style="width: 7%;">No. of Test cases</th>
                <th style="width: 9%;">Status</th>
            </tr>
        </thead>
        <tbody>{''.join(rows)}</tbody>
    </table>
</body>
</html>"""

    Path("report.html").write_text(report_html, encoding="utf-8")