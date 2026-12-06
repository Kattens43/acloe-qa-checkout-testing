from pathlib import Path
import os
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

import pytest
from playwright.sync_api import Page, expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


@pytest.fixture(scope="session")
def serve_site():
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(ROOT), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
    thread.join(timeout=2)


@pytest.fixture
def page():
    # Playwright uses its managed Chromium; CHROMIUM_PATH can override the binary.
    with sync_playwright() as playwright:
        launch_options = {"headless": True, "args": ["--no-sandbox"]}
        if os.environ.get("CHROMIUM_PATH"):
            launch_options["executable_path"] = os.environ["CHROMIUM_PATH"]
        browser = playwright.chromium.launch(**launch_options)
        context = browser.new_context()
        test_page = context.new_page()
        yield test_page
        context.close()
        browser.close()


def open_checkout(page: Page, serve_site: str):
    page.goto(f"{serve_site}/shop-demo.html")
    page.evaluate("localStorage.clear()")
    page.reload()


def test_complete_order_shows_correct_total_and_confirmation(page: Page, serve_site: str):
    """A complete £115 order with WELCOME10 and London delivery totals £123.50."""
    open_checkout(page, serve_site)
    page.get_by_role("button", name="Add to cart").nth(0).click()  # Gift hamper £90
    page.get_by_role("button", name="Add to cart").nth(1).click()  # Scented candle £25
    page.locator("#name").fill("Alice Okafor")
    page.locator("#phone").fill("07700900123")
    page.locator("#promo").fill("WELCOME10")
    page.locator("#apply").click()
    expect(page.locator("#summary")).to_contain_text("£123.50")
    page.locator("#pay").click()
    expect(page.locator("#confirm")).to_contain_text("Thank you, Alice Okafor!")
    expect(page.locator("#confirm")).to_contain_text("Total: GBP 123.50")
    expect(page.locator("#confirm")).to_contain_text("status: paid")


def test_declined_payment_must_not_create_paid_order(page: Page, serve_site: str):
    """A simulated bank decline (phone ending in 0) must not be recorded as paid."""
    open_checkout(page, serve_site)
    page.get_by_role("button", name="Add to cart").nth(0).click()
    page.locator("#name").fill("Sam Customer")
    page.locator("#phone").fill("07700900120")
    page.locator("#pay").click()
    expect(page.locator("#confirm")).not_to_contain_text("status: paid")
    expect(page.locator("#toast")).to_be_visible()
    expect(page.locator("#toast")).to_contain_text("Payment declined")
    orders = page.evaluate("JSON.parse(localStorage.getItem('orderList') || '[]')")
    assert not any(order.get("status") == "paid" for order in orders)


def test_only_one_promo_code_can_be_applied_per_order(page: Page, serve_site: str):
    """The specification allows one promo code per order, not stacked codes."""
    open_checkout(page, serve_site)
    page.get_by_role("button", name="Add to cart").nth(0).click()  # £90
    page.get_by_role("button", name="Add to cart").nth(3).click()  # £120; subtotal £210
    page.locator("#promo").fill("WELCOME10")
    page.locator("#apply").click()
    first_discount = page.locator("#summary tr").nth(1).inner_text()
    page.locator("#promo").fill("THISTLE20")
    page.locator("#apply").click()
    expect(page.locator("#promoMsg")).to_contain_text("Only one")
    assert page.locator("#summary tr").nth(1).inner_text() == first_discount
