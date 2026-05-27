import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_configure(config):
    config.addinivalue_line("markers", "positive: skenario positif")
    config.addinivalue_line("markers", "negative: skenario negatif")


@pytest.fixture(scope="function")
def driver():
    options = Options()

    # Saya pake Brave, kalau mau pake Chrome biasa tinggal hapus baris ini
    options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

    # eager = gak nunggu iklan/gambar selesai load, DOM udah siap langsung jalan
    # ini penting karena automationexercise.com iklannya banyak banget
    options.page_load_strategy = "eager"

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--log-level=3")
    options.add_argument("--silent")
    options.add_argument("--disable-logging")
    options.add_argument("--blink-settings=imagesEnabled=false")  # matiin gambar biar lebih cepet
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
    )

    # Selenium Manager (bawaan Selenium 4.6+) otomatis download chromedriver yang sesuai
    # jadi gak perlu install chromedriver manual atau pake webdriver-manager
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()
    driver.set_page_load_timeout(60)

    yield driver

    driver.quit()
