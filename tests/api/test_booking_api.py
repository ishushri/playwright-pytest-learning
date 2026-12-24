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

booking_payload = {
        "firstname": "Ishwarya",
        "lastname": "Shri",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-03-01",
            "checkout": "2026-03-05"
        },
        "additionalneeds": "Breakfast"
    }

def test_create_booking_should_return_200(playwright: Playwright):
    api_client = playwright.request.new_context()
    response = api_client.post(
        "https://restful-booker.herokuapp.com/booking",
        data=booking_payload
    )
    assert response.status == 200
    booking_data = response.json()

    assert len(booking_data)>0
    assert booking_data["bookingid"] > 0
    assert booking_data["booking"]["firstname"]=='Ishwarya'

    api_client.dispose()

#authenticat & update data
def test_update_booking_with_auth(playwright: Playwright):
    api_client = playwright.request.new_context()
    
    # --- STEP 1: GET THE TOKEN ---
    auth_payload = {
        "username": "admin",
        "password": "password123"
    }
    
    auth_response = api_client.post(
        "https://restful-booker.herokuapp.com/auth",
        data=auth_payload
    )
    
    # Extract the token
    token = auth_response.json()["token"]
    
    # --- STEP 2: UPDATE THE BOOKING (PUT) ---
    # We will update Booking ID 1 (or any active ID)
    booking_id = 1
    
    updated_payload = {
        "firstname": "Ishwarya",
        "lastname": "Updated",  # Changing the last name
        "totalprice": 200,      # Changing the price
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-03-01",
            "checkout": "2026-03-05"
        },
        "additionalneeds": "Dinner"
    }
    
    # We must pass the Token in the headers so the server allows the update
    headers_with_token = {
        "Cookie": f"token={token}"
    }
    
    # Send the PUT request
    response = api_client.put(
        f"https://restful-booker.herokuapp.com/booking/{booking_id}",
        data=updated_payload,
        headers=headers_with_token  # Passing our keycard!
    )
    
    # --- YOUR CHALLENGE: WRITE THE ASSERTIONS ---
    # 1. Assert that the response status is 200 OK
    # 2. Extract the JSON response and assert that the "lastname" is now "Updated"
    # 3. Assert that "additionalneeds" is now "Dinner"
    assert response.status == 200
    assert response.json()["lastname"]=="Updated"
    assert response.json()["additionalneeds"] == "Dinner"
    
    api_client.dispose()