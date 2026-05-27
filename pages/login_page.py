"""
Login Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object untuk halaman Login & Register."""

    # Locators - Login Form
    LOGIN_EMAIL = (By.CSS_SELECTOR, "input[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "input[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[data-qa='login-button']")
    LOGIN_ERROR_MSG = (By.CSS_SELECTOR, "p[style='color: red;']")
    LOGIN_FORM_TITLE = (By.CSS_SELECTOR, ".login-form h2")

    # Locators - Signup Form
    SIGNUP_NAME = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "button[data-qa='signup-button']")
    SIGNUP_ERROR_MSG = (By.CSS_SELECTOR, ".signup-form p[style='color: red;']")
    SIGNUP_FORM_TITLE = (By.CSS_SELECTOR, ".signup-form h2")

    def open_login_page(self):
        """Buka halaman login."""
        self.open("/login")

    def login(self, email, password):
        """Login dengan email dan password."""
        self.type_text(self.LOGIN_EMAIL, email)
        self.type_text(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_login_error(self):
        """Ambil pesan error login."""
        if self.is_element_visible(self.LOGIN_ERROR_MSG, timeout=5):
            return self.get_text(self.LOGIN_ERROR_MSG)
        return ""

    def is_login_form_visible(self):
        """Cek apakah form login terlihat."""
        return self.is_element_visible(self.LOGIN_EMAIL)

    def fill_signup_name(self, name):
        """Isi nama signup."""
        self.type_text(self.SIGNUP_NAME, name)

    def fill_signup_email(self, email):
        """Isi email signup."""
        self.type_text(self.SIGNUP_EMAIL, email)

    def click_signup_button(self):
        """Klik tombol signup."""
        self.click(self.SIGNUP_BUTTON)

    def signup(self, name, email):
        """Klik signup dengan nama dan email."""
        self.fill_signup_name(name)
        self.fill_signup_email(email)
        self.click_signup_button()

    def get_signup_error(self):
        """Ambil pesan error signup."""
        if self.is_element_visible(self.SIGNUP_ERROR_MSG, timeout=5):
            return self.get_text(self.SIGNUP_ERROR_MSG)
        return ""

    def is_on_signup_info_page(self):
        """Cek apakah sudah berada di halaman info signup."""
        return self.wait_for_url_contains("/signup", timeout=5)
