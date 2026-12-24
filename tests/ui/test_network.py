import pytest
from playwright.sync_api import Page, expect

def test_spy_network_requests(page: Page):
    # 1. Create an empty list to store the background request URLs
    captured_urls = []
    
    # 2. START SPYING: Tell Playwright to append every request URL to our list
    # This must be done BEFORE page.goto()!
    page.on("request", lambda request: captured_urls.append(request.url))
    
    # 3. Navigate to the website (this triggers 20+ background requests)
    page.goto("https://www.saucedemo.com/")
    
    # 4. Print the captured URLs to the terminal so we can see them
    print("\n--- CAPTURED BACKGROUND REQUESTS ---")
    for url in captured_urls:
        print(url)
        
    # 5. ASSERTION: Verify that the browser secretly loaded the CSS stylesheet
    # We check if any URL in our list ends with or contains ".css"
    css_loaded = any(".css" in url for url in captured_urls)
    assert css_loaded == True


def test_block_css_visual_result(page: Page):
    # 1. SET THE TRAP: Intercept any CSS request and return an empty body
    # This must be done BEFORE page.goto()!
    page.route(
        "**/assets/*.css", 
        lambda route: route.fulfill(
            status=200, 
            content_type="text/css", 
            body=""  # Send a completely empty file
        )
    )
    
    # 2. Navigate to SauceDemo
    page.goto("https://www.saucedemo.com/")
    
    # 3. Perform Login (Playwright can still do this even without styles!)
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()
    
    # 4. Assert that we still successfully logged in
    expect(page.locator(".title")).to_have_text("Products")
    page.wait_for_timeout(3000)