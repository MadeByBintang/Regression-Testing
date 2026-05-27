"""
Product Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page Object untuk halaman produk."""

    # Search
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    SEARCH_RESULTS_TITLE = (By.CSS_SELECTOR, ".features_items .title.text-center")
    SEARCH_RESULT_ITEMS = (By.CSS_SELECTOR, ".features_items .col-sm-4")

    # Product List
    ALL_PRODUCTS_TITLE = (By.CSS_SELECTOR, ".features_items .title.text-center")
    PRODUCT_ITEMS = (By.CSS_SELECTOR, ".features_items .col-sm-4")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    VIEW_PRODUCT_LINKS = (By.CSS_SELECTOR, ".choose a")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".productinfo .add-to-cart")

    # Product Detail
    PRODUCT_DETAIL_NAME = (By.CSS_SELECTOR, ".product-information h2")
    PRODUCT_DETAIL_PRICE = (By.CSS_SELECTOR, ".product-information span span")
    PRODUCT_DETAIL_CATEGORY = (By.CSS_SELECTOR, ".product-information p")
    ADD_TO_CART_DETAIL = (By.CSS_SELECTOR, ".product-information .btn.btn-default.cart")
    QUANTITY_INPUT = (By.ID, "quantity")

    # Modal
    CONTINUE_SHOPPING_BTN = (By.CSS_SELECTOR, "button.close-modal")
    VIEW_CART_FROM_MODAL = (By.CSS_SELECTOR, ".modal-body .btn.btn-default")

    # Category products
    CATEGORY_TITLE = (By.CSS_SELECTOR, ".features_items h2")

    def open_products_page(self):
        """Buka halaman semua produk."""
        self.open("/products")

    def search_product(self, keyword):
        """Cari produk berdasarkan kata kunci."""
        self.type_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def get_search_results_count(self):
        """Ambil jumlah hasil pencarian."""
        items = self.find_elements(self.SEARCH_RESULT_ITEMS)
        return len(items)

    def is_on_all_products_page(self):
        """Cek apakah berada di halaman All Products."""
        return self.wait_for_url_contains("/products", timeout=5)

    def get_products_count(self):
        """Ambil jumlah produk yang ditampilkan."""
        items = self.find_elements(self.PRODUCT_ITEMS)
        return len(items)

    def view_first_product(self):
        """Lihat detail produk pertama."""
        links = self.find_elements(self.VIEW_PRODUCT_LINKS)
        if links:
            self.driver.execute_script("arguments[0].click();", links[0])

    def is_on_product_detail_page(self):
        """Cek apakah berada di halaman detail produk."""
        return self.wait_for_url_contains("/product_details/", timeout=5)

    def get_product_name(self):
        """Ambil nama produk dari detail page."""
        if self.is_element_visible(self.PRODUCT_DETAIL_NAME):
            return self.get_text(self.PRODUCT_DETAIL_NAME)
        return ""

    def add_product_to_cart(self, index=0):
        """Tambahkan produk ke cart."""
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        if buttons and index < len(buttons):
            self.driver.execute_script("arguments[0].click();", buttons[index])
            return True
        return False

    def add_to_cart_from_detail(self):
        """Tambahkan produk dari halaman detail ke cart."""
        self.click(self.ADD_TO_CART_DETAIL)

    def close_cart_modal(self):
        """Tutup modal keranjang."""
        if self.is_element_visible(self.CONTINUE_SHOPPING_BTN, timeout=3):
            self.click(self.CONTINUE_SHOPPING_BTN)

    def go_to_cart_from_modal(self):
        """Pergi ke cart dari modal."""
        if self.is_element_visible(self.VIEW_CART_FROM_MODAL, timeout=3):
            self.click(self.VIEW_CART_FROM_MODAL)

    def get_product_names_list(self):
        """Ambil daftar nama produk."""
        elements = self.find_elements(self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def is_category_page_displayed(self):
        """Cek apakah halaman kategori ditampilkan."""
        return self.is_element_visible(self.CATEGORY_TITLE, timeout=5)
