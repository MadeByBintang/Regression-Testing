# test data buat semua skenario testing
# saya pisahin di sini biar gak hardcode di dalam test langsung

import random
import string
import time


def generate_random_email():
    """bikin email random pake timestamp biar gak bentrok kalau test dijalanin berkali-kali"""
    ts = str(int(time.time()))
    return f"testuser_{ts}@mailtest.com"


def generate_random_string(n=8):
    return ''.join(random.choices(string.ascii_lowercase, k=n))


# --- login data ---
VALID_EMAIL = "testautomation_demo@mailtest.com"
VALID_PASSWORD = "Test@12345"
VALID_NAME = "Test Automation User"

INVALID_EMAIL = "nonexistent_user_12345@fakeemail.xyz"
INVALID_PASSWORD = "wrongpassword999"
INVALID_EMAIL_FORMAT = "invalid-email-format"   # gak ada @
EMAIL_NO_DOMAIN = "userwithnodomain@"           # ada @ tapi gak ada domain-nya
EMAIL_WITH_SPACES = "  test user@mail.com  "    # spasi di tengah

# --- url ---
BASE_URL = "https://automationexercise.com"
LOGIN_URL = f"{BASE_URL}/login"
REGISTER_URL = f"{BASE_URL}/login"  # halaman register sama login itu satu halaman
PRODUCTS_URL = f"{BASE_URL}/products"
CART_URL = f"{BASE_URL}/view_cart"
CONTACT_URL = f"{BASE_URL}/contact_us"
TEST_CASES_URL = f"{BASE_URL}/test_cases"

# --- form contact ---
CONTACT_NAME = "Test User"
CONTACT_EMAIL = "testcontact@mailtest.com"
CONTACT_SUBJECT = "Test Subject for Automation"
CONTACT_MESSAGE = "This is an automated test message for regression testing purposes."

# --- search ---
SEARCH_KEYWORD_VALID = "dress"
SEARCH_KEYWORD_INVALID = "xyzproductnotexist12345abc"
SEARCH_KEYWORD_EMPTY = ""

# --- register ---
REGISTER_PASSWORD = "Test@12345"
EXISTING_EMAIL = "existing_registered@mailtest.com"

# --- newsletter ---
NEWSLETTER_EMAIL_VALID = "newsletter_test@mailtest.com"
NEWSLETTER_EMAIL_INVALID = "not-an-email"
NEWSLETTER_EMAIL_EMPTY = ""
