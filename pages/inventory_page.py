from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        # Define the Locators
        self.title_span = page.locator(".title")
        self.backpack_add_button = page.locator("#add-to-cart-sauce-labs-backpack")
        self.backpack_remove_button = page.locator("#remove-sauce-labs-backpack")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def add_backpack_to_cart(self):
        self.backpack_add_button.click()

    def remove_backpack_from_cart(self):
        self.backpack_remove_button.click()
