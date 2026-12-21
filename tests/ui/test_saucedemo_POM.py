import pytest
from playwright.sync_api import Page, expect
# Import our Page Objects
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_saucedemo_pom_flow(page: Page):
    # 1. Initialize the Page Objects
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    
    # 2. Navigate and Log in
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    
    # 3. Assertions using POM locators
    expect(inventory_page.title_span).to_have_text("Products")
    
    # 4. Add item to cart
    inventory_page.add_backpack_to_cart()
    
    # 5. Assertions
    expect(inventory_page.backpack_remove_button).to_have_text("Remove")
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.remove_backpack_from_cart()
    expect(inventory_page.cart_badge).to_be_hidden()
    