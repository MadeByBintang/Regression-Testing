"""
Home Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object untuk halaman utama AutomationExercise.com"""

    # Locators
    LOGO = (By.CSS_SELECTOR, "div.logo a img")
    NAV_HOME = (By.CSS_SELECTOR, "a[href='/']")
    NAV_PRODUCTS = (By.CSS_SELECTOR, "a[href='/products']")
    NAV_CART = (By.CSS_SELECTOR, "a[href='/view_cart']")
    NAV_SIGNUP_LOGIN = (By.CSS_SELECTOR, "a[href='/login']")
    NAV_TEST_CASES = (By.CSS_SELECTOR, "a[href='/test_cases']")
    NAV_API_TESTING = (By.CSS_SELECTOR, "a[href='/api_list']")
    NAV_CONTACT_US = (By.CSS_SELECTOR, "a[href='/contact_us']")
    NAV_LOGGED_IN_USER = (By.CSS_SELECTOR, "li a b")
    NAV_LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    NAV_DELETE_ACCOUNT = (By.CSS_SELECTOR, "a[href='/delete_account']")

    # Category
    CATEGORY_WOMEN = (By.CSS_SELECTOR, "a[href='#Women']")
    CATEGORY_MEN = (By.CSS_SELECTOR, "a[href='#Men']")
    WOMEN_DRESS = (By.CSS_SELECTOR, "a[href='/category_products/1']")
    WOMEN_TOPS = (By.CSS_SELECTOR, "a[href='/category_products/2']")
    MEN_TSHIRTS = (By.CSS_SELECTOR, "a[href='/category_products/3']")
    MEN_JEANS = (By.CSS_SELECTOR, "a[href='/category_products/6']")

    # Products on homepage
    FEATURED_PRODUCTS = (By.CSS_SELECTOR, ".features_items .col-sm-4")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".add-to-cart")
    CONTINUE_SHOPPING_BTN = (By.CSS_SELECTOR, "button.close-modal")
    VIEW_CART_BTN = (By.CSS_SELECTOR, "u")

    # Footer
    FOOTER_SUBSCRIPTION_EMAIL = (By.ID, "susbscribe_email")
    FOOTER_SUBSCRIPTION_BUTTON = (By.ID, "subscribe")
    FOOTER_SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#success-subscribe")

    # Slider
    SLIDER_SECTION = (By.CSS_SELECTOR, ".slider-section")

    def open_home_page(self):
        """Buka halaman utama."""
        self.open("/")

    def get_page_title(self):
        """Ambil title halaman."""
        return self.get_title()

    def is_logo_visible(self):
        """Cek apakah logo terlihat."""
        return self.is_element_visible(self.LOGO)

    def navigate_to_products(self):
        """Navigasi ke halaman produk."""
        self.click(self.NAV_PRODUCTS)

    def navigate_to_cart(self):
        """Navigasi ke halaman keranjang."""
        self.click(self.NAV_CART)

    def navigate_to_login(self):
        """Navigasi ke halaman login."""
        self.click(self.NAV_SIGNUP_LOGIN)

    def navigate_to_test_cases(self):
        """Navigasi ke halaman test cases."""
        self.click(self.NAV_TEST_CASES)

    def navigate_to_contact_us(self):
        """Navigasi ke halaman contact us."""
        self.click(self.NAV_CONTACT_US)

    def is_user_logged_in(self):
        """Cek apakah user sudah login."""
        return self.is_element_visible(self.NAV_LOGGED_IN_USER)

    def get_logged_in_username(self):
        """Ambil nama user yang sedang login."""
        return self.get_text(self.NAV_LOGGED_IN_USER)

    def logout(self):
        """Logout dari akun."""
        self.click(self.NAV_LOGOUT)

    def subscribe_newsletter(self, email):
        """Subscribe newsletter di footer."""
        self.scroll_to_bottom()
        self.type_text(self.FOOTER_SUBSCRIPTION_EMAIL, email)
        self.click(self.FOOTER_SUBSCRIPTION_BUTTON)

    def is_subscription_success(self):
        """Cek apakah subscribe berhasil."""
        return self.is_element_visible(self.FOOTER_SUCCESS_MESSAGE, timeout=5)

    def get_subscription_message(self):
        """Ambil pesan subscribe."""
        return self.get_text(self.FOOTER_SUCCESS_MESSAGE)

    def click_category_women(self):
        """Klik kategori Women."""
        self.click(self.CATEGORY_WOMEN)

    def click_category_men(self):
        """Klik kategori Men."""
        self.click(self.CATEGORY_MEN)

    def click_women_dress(self):
        """Klik sub-kategori Women Dress."""
        self.click(self.WOMEN_DRESS)

    def click_men_tshirts(self):
        """Klik sub-kategori Men T-Shirts."""
        self.click(self.MEN_TSHIRTS)

    def add_first_product_to_cart(self):
        """Tambahkan produk pertama ke cart."""
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        if buttons:
            self.driver.execute_script("arguments[0].click();", buttons[0])
            return True
        return False

    def close_cart_modal(self):
        """Tutup modal cart."""
        if self.is_element_visible(self.CONTINUE_SHOPPING_BTN, timeout=3):
            self.click(self.CONTINUE_SHOPPING_BTN)
