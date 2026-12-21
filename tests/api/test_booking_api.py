import pytest
from playwright.sync_api import Playwright

# We use the default 'playwright' fixture provided out-of-the-box
def test_get_all_bookings_should_return_200(playwright: Playwright):
    
    # 1. Create a clean API client context
    api_client = playwright.request.new_context()
    
    # 2. Send the GET request
    response = api_client.get("https://restful-booker.herokuapp.com/booking")
    
    # 3. Assertions
    assert response.status == 200
    assert len(response.json()) > 0
    
    # 4. Clean up (dispose) the client context (Best Practice!)
    api_client.dispose()