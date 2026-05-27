"""
Base class buat semua page object.
Isinya method-method yang sering dipake di semua halaman
biar gak nulis ulang terus.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
import time


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 8)
        self.base_url = "https://automationexercise.com"

    def open(self, path=""):
        """
        Buka halaman. Kalau timeout karena iklan/resource luar belum kelar,
        kita tangkap aja dan lanjut — DOM-nya biasanya udah ready kok.
        """
        try:
            self.driver.get(self.base_url + path)
        except TimeoutException:
            pass  # eager mode, DOM udah siap walau resource luar belum kelar

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()

    def type_text(self, locator, text):
        el = self.find_element(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, locator):
        el = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", el)
        time.sleep(0.5)

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)

    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, fragment, timeout=6):
        try:
            WebDriverWait(self.driver, timeout).until(EC.url_contains(fragment))
            return True
        except TimeoutException:
            return False

    def wait_for_text_in_element(self, locator, text, timeout=6):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.text_to_be_present_in_element(locator, text)
            )
            return True
        except TimeoutException:
            return False

    def dismiss_alert_if_present(self):
        try:
            self.driver.switch_to.alert.accept()
        except Exception:
            pass

    def get_element_attribute(self, locator, attr):
        return self.find_element(locator).get_attribute(attr)

    def hover_over(self, locator):
        el = self.find_element(locator)
        ActionChains(self.driver).move_to_element(el).perform()

    def js_click(self, locator):
        el = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def accept_cookies_if_present(self):
        try:
            btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.ID, "cookie-accept"))
            )
            btn.click()
        except Exception:
            pass
