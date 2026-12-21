import pytest
from playwright.sync_api import Page, expect

def test_saucedemo_login_page(page: Page):
    # 1. Go to the SauceDemo website
    page.goto("https://www.saucedemo.com/")
    
    # 2. Verify the page title is correct using Playwright's auto-waiting assertion
    expect(page).to_have_title("Swag Labs")

def test_saucedemo_login_flow(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()
    header_title = page.locator(".title")
    expect(header_title).to_have_text("Products")

    # 2. Locate the "Add to cart" button
    add_button = page.locator("#add-to-cart-sauce-labs-backpack")
    
    # Verify it initially says "Add to cart"
    expect(add_button).to_have_text("Add to cart")
    
    # 3. Click the button
    add_button.click()
    
    # 4. ASSERTION: Verify the button has changed to "Remove"
    # Note: The ID changed to "#remove-sauce-labs-backpack"
    remove_button = page.locator("#remove-sauce-labs-backpack")
    expect(remove_button).to_have_text("Remove")
    expect(page.locator(".shopping_cart_badge")).to_contain_text("1")
    