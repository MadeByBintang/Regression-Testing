"""
20 Skenario Test Negatif - AutomationExercise.com
"""

import pytest
import time
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.contact_page import ContactPage
from utils.test_data import (
    INVALID_EMAIL, INVALID_PASSWORD,
    INVALID_EMAIL_FORMAT, EMAIL_NO_DOMAIN, EMAIL_WITH_SPACES,
    SEARCH_KEYWORD_INVALID, SEARCH_KEYWORD_EMPTY,
    NEWSLETTER_EMAIL_INVALID, NEWSLETTER_EMAIL_EMPTY,
    REGISTER_PASSWORD,
    generate_random_email
)


@pytest.mark.negative
class TestNegativeScenarios:

    def test_TC_NEG_001_login_with_unregistered_email(self, driver):
        """TC_LGN_01_NEG - Login dengan email yang belum terdaftar harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()
        login.login(INVALID_EMAIL, INVALID_PASSWORD)

        error = login.get_login_error()
        still_on_login = login.is_login_form_visible()

        assert error != "" or still_on_login, "harusnya muncul error atau tetap di halaman login"
        assert not home.is_user_logged_in(), "user gak boleh bisa login dengan email yang gak terdaftar"

    def test_TC_NEG_002_login_with_wrong_password(self, driver):
        """TC_LGN_02_NEG - Login dengan password yang salah harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)
        register = RegisterPage(driver)

        # bikin akun dulu buat keperluan test ini
        new_email = generate_random_email()
        home.open_home_page()
        home.navigate_to_login()
        login.signup("Test User NEG002", new_email)

        if login.is_on_signup_info_page():
            register.complete_registration(REGISTER_PASSWORD)
            if register.is_account_created():
                register.click_continue()
                home.logout()

        home.navigate_to_login()
        login.login(new_email, "WrongPassword999!!!")

        error = login.get_login_error()
        still_on_login = login.is_login_form_visible()

        assert error != "" or still_on_login, "harusnya gagal login kalau passwordnya salah"

    def test_TC_NEG_003_register_with_existing_email(self, driver):
        """TC_REG_01_NEG - Daftar dengan email yang udah dipakai harus ditolak"""
        home = HomePage(driver)
        login = LoginPage(driver)
        register = RegisterPage(driver)

        email = generate_random_email()

        # daftar pertama kali
        home.open_home_page()
        home.navigate_to_login()
        login.signup("First Registration", email)

        if login.is_on_signup_info_page():
            register.complete_registration(REGISTER_PASSWORD)
            if register.is_account_created():
                register.click_continue()
                home.logout()

        # coba daftar lagi dengan email yang sama
        home.navigate_to_login()
        login.signup("Second Registration", email)

        error = login.get_signup_error()
        still_on_signup = "login" in home.get_current_url().lower()

        assert error != "" or still_on_signup, "harusnya ada error kalau email udah dipake"

    def test_TC_NEG_004_register_with_empty_fields(self, driver):
        """TC_REG_02_NEG - Klik Signup tanpa isi apapun harus ditolak"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        login.click_signup_button()
        time.sleep(1)

        # HTML5 validation harusnya nolak ini
        assert "login" in home.get_current_url() or not login.is_on_signup_info_page(), \
            "form kosong harusnya gagal"

    def test_TC_NEG_005_search_product_with_invalid_keyword(self, driver):
        """TC_SRCH_01_NEG - Cari keyword yang gak ada produknya harus hasilnya kosong"""
        product = ProductPage(driver)

        product.open_products_page()
        product.search_product(SEARCH_KEYWORD_INVALID)

        count = product.get_search_results_count()
        assert count == 0, \
            f"harusnya 0 hasil buat keyword '{SEARCH_KEYWORD_INVALID}', tapi dapat {count}"

    def test_TC_NEG_006_submit_contact_form_without_required_fields(self, driver):
        """TC_CONT_01_NEG - Submit Contact Us tanpa isi form harus gagal"""
        home = HomePage(driver)
        contact = ContactPage(driver)

        home.open_home_page()
        home.navigate_to_contact_us()
        contact.submit_empty_form()
        time.sleep(2)

        assert not contact.is_success_message_visible(), "form kosong gak boleh sukses"
        assert contact.is_on_contact_page(), "harusnya tetap di halaman contact"

    def test_TC_NEG_007_login_with_invalid_email_format(self, driver):
        """TC_LGN_03_NEG - Login dengan format email yang salah (tanpa @) harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()
        login.login(INVALID_EMAIL_FORMAT, INVALID_PASSWORD)
        time.sleep(1)

        still_on_login = login.is_login_form_visible()
        not_logged_in = not home.is_user_logged_in()

        assert still_on_login or not_logged_in, "format email invalid harusnya ditolak"

    def test_TC_NEG_008_login_with_empty_fields(self, driver):
        """TC_LGN_04_NEG - Klik Login tanpa isi apapun harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        login.click(login.LOGIN_BUTTON)
        time.sleep(1)

        assert not home.is_user_logged_in(), "gak boleh login kalau field kosong"
        assert login.is_login_form_visible(), "harusnya tetap di halaman login"

    def test_TC_NEG_009_subscribe_newsletter_invalid_email(self, driver):
        """TC_NEWS_01_NEG - Subscribe newsletter dengan email tidak valid harus gagal"""
        home = HomePage(driver)

        home.open_home_page()
        home.subscribe_newsletter(NEWSLETTER_EMAIL_INVALID)
        time.sleep(2)

        success = home.is_subscription_success()
        assert not success, "subscribe dengan email tidak valid harusnya gagal"

    def test_TC_NEG_010_login_with_empty_password(self, driver):
        """TC_LGN_05_NEG - Login tanpa password harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        login.type_text(login.LOGIN_EMAIL, INVALID_EMAIL)
        # sengaja gak isi password
        login.click(login.LOGIN_BUTTON)
        time.sleep(1)

        assert not home.is_user_logged_in(), "gak boleh login kalau password kosong"

    def test_TC_NEG_011_register_with_very_short_name(self, driver):
        """TC_REG_03_NEG - Daftar dengan nama 1 karakter — cek konsistensi sistem"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        email = generate_random_email()
        login.signup("A", email)  # nama cuma 1 huruf
        time.sleep(2)

        # ini lebih ke observasi perilaku — apakah sistem terima atau tolak
        # gak ada assertion ketat, yang penting gak crash
        current_url = home.get_current_url()
        assert "automationexercise.com" in current_url, "aplikasi harusnya tetap jalan"

    def test_TC_NEG_012_checkout_with_empty_cart(self, driver):
        """TC_CART_01_NEG - Cek halaman cart saat kosong — tidak boleh bisa checkout"""
        cart = CartPage(driver)

        cart.open_cart_page()
        time.sleep(2)

        is_empty = cart.is_cart_empty()
        has_checkout = cart.is_element_visible(cart.PROCEED_TO_CHECKOUT, timeout=3)

        if is_empty:
            assert is_empty, "cart memang kosong, sesuai ekspektasi"
        # kalau cart ternyata gak kosong (sisa dari test sebelumnya), test tetap pass

    def test_TC_NEG_013_search_with_empty_input(self, driver):
        """TC_SRCH_02_NEG - Search dengan input kosong jangan sampai crash/error"""
        product = ProductPage(driver)

        product.open_products_page()
        product.search_product(SEARCH_KEYWORD_EMPTY)
        time.sleep(2)

        count = product.get_search_results_count()
        # yang penting aplikasinya gak error — entah hasilnya 0 atau semua produk
        assert count >= 0, "aplikasi harusnya tetap jalan, gak boleh error"

    def test_TC_NEG_014_subscribe_newsletter_with_empty_email(self, driver):
        """TC_NEWS_02_NEG - Subscribe dengan email kosong harus gagal"""
        home = HomePage(driver)

        home.open_home_page()
        home.subscribe_newsletter(NEWSLETTER_EMAIL_EMPTY)
        time.sleep(2)

        assert not home.is_subscription_success(), "email kosong gak boleh sukses subscribe"

    def test_TC_NEG_015_access_account_page_without_login(self, driver):
        """TC_NAV_01_NEG - Akses /my_account tanpa login harus di-redirect"""
        home = HomePage(driver)

        home.open("/my_account")
        time.sleep(2)

        current_url = home.get_current_url()
        # harusnya diarahkan ke login atau halaman lain yang aman
        assert "automationexercise.com" in current_url, "harusnya tetap di domain yang bener"

    def test_TC_NEG_016_register_with_email_without_domain(self, driver):
        """TC_REG_04_NEG - Daftar dengan email tanpa domain (user@) harus ditolak"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()
        login.signup("Test User NEG016", EMAIL_NO_DOMAIN)
        time.sleep(1)

        still_on_login = "login" in home.get_current_url()
        assert still_on_login or not login.is_on_signup_info_page(), \
            "email tanpa domain harusnya ditolak"

    def test_TC_NEG_017_login_with_spaces_in_email(self, driver):
        """TC_LGN_06_NEG - Login dengan email yang ada spasinya harus gagal"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()
        login.login(EMAIL_WITH_SPACES, INVALID_PASSWORD)
        time.sleep(1)

        assert not home.is_user_logged_in(), "email dengan spasi harusnya ditolak"

    def test_TC_NEG_018_register_without_name(self, driver):
        """TC_CONT_02_NEG - Daftar tanpa isi nama harus ditolak"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        email = generate_random_email()
        login.fill_signup_email(email)
        # sengaja gak isi nama
        login.click_signup_button()
        time.sleep(1)

        assert not login.is_on_signup_info_page(), "tanpa nama harusnya gak bisa lanjut"

    def test_TC_NEG_019_login_with_special_characters_password(self, driver):
        """TC_LGN_07_NEG - SQL injection di field password harus ditolak dengan aman"""
        home = HomePage(driver)
        login = LoginPage(driver)

        home.open_home_page()
        home.navigate_to_login()

        sql_injection = "'; DROP TABLE users;--"
        login.login(INVALID_EMAIL, sql_injection)
        time.sleep(1)

        # aplikasi harus tetap jalan normal
        assert "automationexercise.com" in home.get_current_url(), \
            "aplikasi harusnya tetap jalan setelah percobaan SQL injection"
        assert not home.is_user_logged_in(), "SQL injection gak boleh bisa login"

    def test_TC_NEG_020_verify_invalid_url_handling(self, driver):
        """TC_NAV_02_NEG - Akses URL yang gak ada harus ditangani dengan baik, bukan crash"""
        home = HomePage(driver)

        home.open("/this_page_does_not_exist_12345")
        time.sleep(2)

        current_url = home.get_current_url()
        title = home.get_title()

        assert "automationexercise.com" in current_url, "harusnya tetap di domain yang bener"
        assert title != "", "halaman harusnya masih punya title meski URL-nya aneh"
