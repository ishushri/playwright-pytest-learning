import pytest
from playwright.sync_api import Page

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