"""
20 Skenario Test Positif - AutomationExercise.com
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
    VALID_EMAIL, VALID_PASSWORD, VALID_NAME,
    SEARCH_KEYWORD_VALID,
    CONTACT_NAME, CONTACT_EMAIL, CONTACT_SUBJECT, CONTACT_MESSAGE,
    NEWSLETTER_EMAIL_VALID,
    REGISTER_PASSWORD,
    generate_random_email, generate_random_string,
    BASE_URL
)


@pytest.mark.positive
class TestPositiveScenarios:

    def test_TC_POS_001_register_new_user(self, driver):
        """TC_REG_01_POS - Registrasi dengan data valid harus berhasil"""
        home = HomePage(driver)
        login = LoginPage(driver)
        register = RegisterPage(driver)

        new_email = generate_random_email()
        new_name = generate_random_string(8)

        home.open_home_page()
        home.navigate_to_login()
        login.signup(new_name, new_email)

        assert login.is_on_signup_info_page(), "harusnya masuk ke halaman isi detail akun"

        register.complete_registration(REGISTER_PASSWORD)

        assert register.is_account_created(), "harusnya muncul 'Account Created!'"

    def test_TC_POS_002_login_with_valid_credentials(self, driver):
        """TC_LGN_01_POS - Login dengan email & password valid harus berhasil"""
        home = HomePage(driver)
        login = LoginPage(driver)
        register = RegisterPage(driver)

        # buat akun baru dulu biar bisa login
        new_email = generate_random_email()
        home.open_home_page()
        home.navigate_to_login()
        login.signup("Valid User", new_email)

        if login.is_on_signup_info_page():
            register.complete_registration(REGISTER_PASSWORD)
            if register.is_account_created():
                register.click_continue()
                home.logout()

        # sekarang baru login
        home.navigate_to_login()
        login.login(new_email, REGISTER_PASSWORD)

        assert home.is_user_logged_in(), "nama user harusnya muncul di navbar setelah login"

    def test_TC_POS_003_logout_successfully(self, driver):
        """TC_LGOUT_01_POS - Logout dari akun harus berhasil"""
        home = HomePage(driver)
        login = LoginPage(driver)
        register = RegisterPage(driver)

        new_email = generate_random_email()
        home.open_home_page()
        home.navigate_to_login()
        login.signup("Logout Test User", new_email)

        if login.is_on_signup_info_page():
            register.complete_registration(REGISTER_PASSWORD)
            if register.is_account_created():
                register.click_continue()

        assert home.is_user_logged_in(), "user harus login dulu sebelum logout"

        home.logout()

        assert "login" in home.get_current_url().lower() or \
               home.is_element_visible(login.LOGIN_EMAIL, timeout=5), \
            "setelah logout harusnya diarahkan ke halaman login"

    def test_TC_POS_004_search_product_with_valid_keyword(self, driver):
        """TC_SRCH_01_POS - Pencarian dengan keyword valid harus tampil hasilnya"""
        product = ProductPage(driver)

        product.open_products_page()
        product.search_product(SEARCH_KEYWORD_VALID)

        count = product.get_search_results_count()
        assert count > 0, f"harusnya ada produk yang ketemu buat keyword '{SEARCH_KEYWORD_VALID}'"

    def test_TC_POS_005_add_product_to_cart(self, driver):
        """TC_CART_01_POS - Tambah produk ke cart harus berhasil"""
        product = ProductPage(driver)
        cart = CartPage(driver)

        product.open_products_page()
        time.sleep(1)

        product.add_product_to_cart(index=0)
        time.sleep(2)
        product.close_cart_modal()
        time.sleep(1)

        cart.open_cart_page()

        count = cart.get_cart_items_count()
        assert count > 0, "harusnya ada minimal 1 item di cart"

    def test_TC_POS_006_view_product_detail(self, driver):
        """TC_PRD_01_POS - Halaman detail produk harus tampil dengan lengkap"""
        product = ProductPage(driver)

        product.open_products_page()
        time.sleep(1)
        product.view_first_product()

        assert product.is_on_product_detail_page(), "harusnya masuk ke halaman detail produk"
        assert product.get_product_name() != "", "nama produk harusnya tampil"

    def test_TC_POS_007_navigate_to_all_products(self, driver):
        """TC_NAV_01_POS - Klik Products di navbar harus buka halaman All Products"""
        home = HomePage(driver)
        product = ProductPage(driver)

        home.open_home_page()
        home.navigate_to_products()

        assert product.is_on_all_products_page(), "harusnya masuk ke halaman /products"
        assert product.get_products_count() > 0, "harusnya ada produk yang ditampilin"

    def test_TC_POS_008_homepage_accessible(self, driver):
        """TC_NAV_02_POS - Homepage harus bisa diakses dan logo tampil"""
        home = HomePage(driver)

        home.open_home_page()

        assert "automationexercise.com" in home.get_current_url()
        assert home.is_logo_visible(), "logo harusnya keliatan di homepage"

    def test_TC_POS_009_submit_contact_form_with_valid_data(self, driver):
        """TC_CONT_01_POS - Submit form Contact Us dengan data lengkap harus sukses"""
        home = HomePage(driver)
        contact = ContactPage(driver)

        home.open_home_page()
        home.navigate_to_contact_us()

        assert contact.is_on_contact_page()

        contact.fill_contact_form(CONTACT_NAME, CONTACT_EMAIL, CONTACT_SUBJECT, CONTACT_MESSAGE)
        contact.submit_form()

        assert contact.is_success_message_visible(), "harusnya muncul pesan sukses setelah submit"

    def test_TC_POS_010_navigate_to_women_category(self, driver):
        """TC_CAT_01_POS - Kategori Women > Dress harus tampil produknya"""
        home = HomePage(driver)
        product = ProductPage(driver)

        home.open_home_page()
        home.click_category_women()
        time.sleep(1)
        home.click_women_dress()
        time.sleep(2)

        assert "category_products" in home.get_current_url(), \
            "harusnya masuk ke halaman kategori produk"
        assert product.get_products_count() > 0

    def test_TC_POS_011_navigate_to_men_category(self, driver):
        """TC_CAT_02_POS - Kategori Men > T-Shirts harus tampil produknya"""
        home = HomePage(driver)
        product = ProductPage(driver)

        home.open_home_page()
        home.click_category_men()
        time.sleep(1)
        home.click_men_tshirts()
        time.sleep(2)

        assert "category_products" in home.get_current_url()
        assert product.get_products_count() > 0

    def test_TC_POS_012_navigate_to_test_cases_page(self, driver):
        """TC_NAV_03_POS - Halaman Test Cases harus bisa diakses dari navbar"""
        home = HomePage(driver)

        home.open_home_page()
        home.navigate_to_test_cases()

        assert "test_cases" in home.get_current_url()

    def test_TC_POS_013_subscribe_newsletter_footer(self, driver):
        """TC_NEWS_01_POS - Subscribe newsletter di footer dengan email valid harus sukses"""
        home = HomePage(driver)

        home.open_home_page()
        home.subscribe_newsletter(NEWSLETTER_EMAIL_VALID)

        assert home.is_subscription_success(), "harusnya muncul pesan sukses subscribe"

    def test_TC_POS_014_delete_product_from_cart(self, driver):
        """TC_CART_02_POS - Hapus produk dari cart harus berhasil"""
        product = ProductPage(driver)
        cart = CartPage(driver)

        product.open_products_page()
        time.sleep(1)
        product.add_product_to_cart(index=0)
        time.sleep(2)
        product.close_cart_modal()

        cart.open_cart_page()
        before = cart.get_cart_items_count()
        assert before > 0, "harus ada item dulu sebelum dihapus"

        cart.delete_first_item()
        time.sleep(2)

        after = cart.get_cart_items_count()
        assert after < before, "jumlah item harus berkurang setelah dihapus"

    def test_TC_POS_015_verify_cart_quantity_increases(self, driver):
        """TC_CART_03_POS - Tambah 2 produk berbeda, cart harus tampil 2 item"""
        product = ProductPage(driver)
        cart = CartPage(driver)

        product.open_products_page()
        time.sleep(1)

        product.add_product_to_cart(index=0)
        time.sleep(2)
        product.close_cart_modal()
        time.sleep(1)

        product.add_product_to_cart(index=1)
        time.sleep(2)
        product.close_cart_modal()
        time.sleep(1)

        cart.open_cart_page()
        count = cart.get_cart_items_count()

        assert count >= 2, f"harusnya minimal 2 item di cart, tapi cuma ada {count}"

    def test_TC_POS_016_verify_checkout_page(self, driver):
        """TC_CHCK_01_POS - Klik Proceed to Checkout harus tampil modal atau halaman checkout"""
        product = ProductPage(driver)
        cart = CartPage(driver)

        product.open_products_page()
        time.sleep(1)
        product.add_product_to_cart(index=0)
        time.sleep(2)
        product.close_cart_modal()

        cart.open_cart_page()
        assert cart.get_cart_items_count() > 0

        cart.proceed_to_checkout()
        time.sleep(2)

        current_url = cart.get_current_url()
        modal_visible = cart.is_element_visible(cart.LOGIN_TO_CHECKOUT, timeout=3)
        checkout_page = "checkout" in current_url

        assert modal_visible or checkout_page, "harusnya modal login atau halaman checkout muncul"

    def test_TC_POS_017_verify_homepage_title(self, driver):
        """TC_NAV_04_POS - Title halaman utama harus mengandung 'Automation Exercise'"""
        home = HomePage(driver)

        home.open_home_page()

        title = home.get_page_title()
        assert "Automation Exercise" in title, f"title gak sesuai: '{title}'"

    def test_TC_POS_018_navigate_to_contact_us(self, driver):
        """TC_CONT_02_POS - Halaman Contact Us harus bisa dibuka dan form-nya tampil"""
        home = HomePage(driver)
        contact = ContactPage(driver)

        home.open_home_page()
        home.navigate_to_contact_us()

        assert contact.is_on_contact_page()
        assert contact.is_contact_form_visible(), "form contact harusnya keliatan"

    def test_TC_POS_019_subscribe_newsletter_from_products_page(self, driver):
        """TC_NEWS_02_POS - Subscribe newsletter dari halaman Products juga harus bisa"""
        home = HomePage(driver)
        product = ProductPage(driver)

        product.open_products_page()
        time.sleep(1)

        home.subscribe_newsletter("products_newsletter@mailtest.com")

        assert home.is_subscription_success()

    def test_TC_POS_020_verify_navbar_links_functional(self, driver):
        """TC_NAV_05_POS - Semua link di navbar harus bisa diklik dan mengarah ke URL yang bener"""
        home = HomePage(driver)

        home.open_home_page()

        home.navigate_to_products()
        assert "products" in home.get_current_url()

        home.open_home_page()

        home.navigate_to_cart()
        assert "view_cart" in home.get_current_url()

        home.open_home_page()

        home.navigate_to_login()
        assert "login" in home.get_current_url()
