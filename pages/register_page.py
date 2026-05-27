"""
Register Page Object - untuk halaman registrasi detail akun
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class RegisterPage(BasePage):
    """Page Object untuk halaman registrasi detail."""

    # Account Information
    GENDER_MR = (By.ID, "id_gender1")
    GENDER_MRS = (By.ID, "id_gender2")
    PASSWORD = (By.ID, "password")
    DAY = (By.ID, "days")
    MONTH = (By.ID, "months")
    YEAR = (By.ID, "years")
    NEWSLETTER_CHECKBOX = (By.ID, "newsletter")
    SPECIAL_OFFERS_CHECKBOX = (By.ID, "optin")

    # Address Information
    FIRST_NAME = (By.ID, "first_name")
    LAST_NAME = (By.ID, "last_name")
    COMPANY = (By.ID, "company")
    ADDRESS1 = (By.ID, "address1")
    ADDRESS2 = (By.ID, "address2")
    COUNTRY = (By.ID, "country")
    STATE = (By.ID, "state")
    CITY = (By.ID, "city")
    ZIPCODE = (By.ID, "zipcode")
    MOBILE = (By.ID, "mobile_number")

    # Submit
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "button[data-qa='create-account']")

    # Success
    ACCOUNT_CREATED_TITLE = (By.CSS_SELECTOR, "h2[data-qa='account-created'] b")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "a[data-qa='continue-button']")

    def fill_account_info(self, password, day="1", month="1", year="1990"):
        """Isi informasi akun."""
        self.click(self.GENDER_MR)
        self.type_text(self.PASSWORD, password)
        Select(self.find_element(self.DAY)).select_by_value(day)
        Select(self.find_element(self.MONTH)).select_by_value(month)
        Select(self.find_element(self.YEAR)).select_by_value(year)

    def fill_address_info(
        self,
        first_name="Test",
        last_name="User",
        address="123 Test Street",
        country="United States",
        state="California",
        city="Los Angeles",
        zipcode="90001",
        mobile="1234567890"
    ):
        """Isi informasi alamat."""
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.ADDRESS1, address)
        Select(self.find_element(self.COUNTRY)).select_by_visible_text(country)
        self.type_text(self.STATE, state)
        self.type_text(self.CITY, city)
        self.type_text(self.ZIPCODE, zipcode)
        self.type_text(self.MOBILE, mobile)

    def click_create_account(self):
        """Klik tombol Create Account."""
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def is_account_created(self):
        """Cek apakah akun berhasil dibuat."""
        return self.is_element_visible(self.ACCOUNT_CREATED_TITLE, timeout=10)

    def click_continue(self):
        """Klik tombol Continue setelah akun dibuat."""
        self.click(self.CONTINUE_BUTTON)

    def complete_registration(self, password):
        """Lengkapi proses registrasi dengan data default."""
        self.fill_account_info(password)
        self.fill_address_info()
        self.click_create_account()
