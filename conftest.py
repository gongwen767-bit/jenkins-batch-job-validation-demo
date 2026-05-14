import os
import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.job_page import JobPage
from utils.logger import logger


@pytest.fixture(scope="session")
def browser():
    headless = os.getenv("HEADLESS", "false").lower() == "true"

    with sync_playwright() as p:
        logger.info(f"Launching Chromium browser. headless={headless}")
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()
        logger.info("Browser closed")


@pytest.fixture
def page(browser, request):
    page = browser.new_page()
    logger.info(f"=== Start test: {request.node.name} ===")

    yield page

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs("artifacts/screenshots", exist_ok=True)
        screenshot_path = f"artifacts/screenshots/{request.node.name}.png"
        page.screenshot(path=screenshot_path, full_page=True)
        logger.error(f"Test failed. Screenshot saved to: {screenshot_path}")

    page.close()
    logger.info(f"=== End test: {request.node.name} ===")


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def job_page(page):
    return JobPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
