"""
Contact Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import os


class ContactPage(BasePage):
    """Page Object untuk halaman Contact Us."""

    # Form Fields
    CONTACT_TITLE = (By.CSS_SELECTOR, ".contact-form h2")
    NAME_INPUT = (By.CSS_SELECTOR, "input[data-qa='name']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[data-qa='email']")
    SUBJECT_INPUT = (By.CSS_SELECTOR, "input[data-qa='subject']")
    MESSAGE_INPUT = (By.CSS_SELECTOR, "textarea[data-qa='message']")
    UPLOAD_FILE = (By.CSS_SELECTOR, "input[name='upload_file']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "input[data-qa='submit-button']")

    # Result
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".status.alert.alert-success")
    HOME_BUTTON = (By.CSS_SELECTOR, ".btn.btn-success.btn-lg")

    def open_contact_page(self):
        """Buka halaman contact us."""
        self.open("/contact_us")

    def fill_contact_form(self, name, email, subject, message):
        """Isi form contact us."""
        self.type_text(self.NAME_INPUT, name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.SUBJECT_INPUT, subject)
        self.type_text(self.MESSAGE_INPUT, message)

    def submit_form(self):
        """Submit form dan handle alert."""
        self.click(self.SUBMIT_BUTTON)
        self.dismiss_alert_if_present()

    def is_success_message_visible(self):
        """Cek apakah pesan sukses terlihat."""
        return self.is_element_visible(self.SUCCESS_MESSAGE, timeout=5)

    def get_success_message(self):
        """Ambil pesan sukses."""
        return self.get_text(self.SUCCESS_MESSAGE)

    def is_on_contact_page(self):
        """Cek apakah berada di halaman contact us."""
        return self.wait_for_url_contains("/contact_us", timeout=5)

    def is_contact_form_visible(self):
        """Cek apakah form contact us terlihat."""
        return self.is_element_visible(self.NAME_INPUT)

    def submit_empty_form(self):
        """Submit form kosong."""
        self.click(self.SUBMIT_BUTTON)
        self.dismiss_alert_if_present()
