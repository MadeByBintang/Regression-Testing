"""
Cart Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object untuk halaman keranjang belanja."""

    # Cart Items
    CART_ITEMS = (By.CSS_SELECTOR, "#cart_info_table tbody tr")
    CART_PRODUCT_NAMES = (By.CSS_SELECTOR, ".cart_description h4 a")
    CART_PRODUCT_PRICES = (By.CSS_SELECTOR, ".cart_price p")
    CART_PRODUCT_QUANTITIES = (By.CSS_SELECTOR, ".cart_quantity button")
    CART_TOTAL_PRICES = (By.CSS_SELECTOR, ".cart_total_price")
    DELETE_BUTTONS = (By.CSS_SELECTOR, ".cart_quantity_delete")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "#empty_cart p")

    # Checkout
    PROCEED_TO_CHECKOUT = (By.CSS_SELECTOR, "a.btn.btn-default.check_out")
    LOGIN_TO_CHECKOUT = (By.CSS_SELECTOR, ".modal-body a[href='/login']")

    def open_cart_page(self):
        """Buka halaman cart."""
        self.open("/view_cart")

    def get_cart_items_count(self):
        """Ambil jumlah item di cart."""
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def get_product_names_in_cart(self):
        """Ambil daftar nama produk di cart."""
        elements = self.find_elements(self.CART_PRODUCT_NAMES)
        return [el.text for el in elements]

    def delete_first_item(self):
        """Hapus item pertama dari cart."""
        buttons = self.find_elements(self.DELETE_BUTTONS)
        if buttons:
            self.driver.execute_script("arguments[0].click();", buttons[0])
            return True
        return False

    def is_cart_empty(self):
        """Cek apakah cart kosong."""
        return self.is_element_visible(self.EMPTY_CART_MESSAGE, timeout=5)

    def proceed_to_checkout(self):
        """Lanjutkan ke checkout."""
        self.click(self.PROCEED_TO_CHECKOUT)

    def click_login_to_checkout(self):
        """Klik login untuk checkout."""
        if self.is_element_visible(self.LOGIN_TO_CHECKOUT, timeout=3):
            self.click(self.LOGIN_TO_CHECKOUT)

    def is_on_cart_page(self):
        """Cek apakah berada di halaman cart."""
        return self.wait_for_url_contains("/view_cart", timeout=5)
