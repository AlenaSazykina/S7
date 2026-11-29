import os
import pytest
from selenium import webdriver

URL = "https://www.s7.ru/"

# Для запуска в CI/песочнице без системного Chrome можно задать переменные
# окружения (по умолчанию поведение не меняется):
#   CHROME_BIN=/path/to/chrome CHROMEDRIVER_BIN=/path/to/chromedriver HEADLESS=1 pytest
CHROME_BIN = os.environ.get("CHROME_BIN")
CHROMEDRIVER_BIN = os.environ.get("CHROMEDRIVER_BIN")
HEADLESS = os.environ.get("HEADLESS", "").lower() in ("1", "true", "yes")

def get_default_chrome_options():
    options = webdriver.ChromeOptions()
    if CHROME_BIN:
        options.binary_location = CHROME_BIN
    options.add_argument("--no-sandbox")
    options.accept_insecure_certs = True
    options.page_load_strategy = 'normal'
    options.browser_version = 'stable'
    options.add_argument(
    f"--user-agent={'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.135 YaBrowser/21.6.2.855 Yowser/2.5 Safari/537.36'}")
    options.add_experimental_option("useAutomationExtension", False)
    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
    return options

@pytest.fixture(scope="module")
def driverChrome():
    """Initializes and returns a Chrome WebDriver instance."""
    print("\nInitializing WebDriverCHROME...")
    kwargs = {}
    if CHROMEDRIVER_BIN:
        kwargs["service"] = webdriver.ChromeService(executable_path=CHROMEDRIVER_BIN)
    driver = webdriver.Chrome(options=get_default_chrome_options(), **kwargs)
    if HEADLESS:
        driver.set_window_size(1920, 1080)
    else:
        driver.maximize_window()
    driver.implicitly_wait(0.5)
    yield driver
    driver.quit()


@pytest.fixture(scope="module")
def driverEdge():
    print("\nInitializing WebDriverEDGE...")
    driver = webdriver.Edge()
    driver.maximize_window()
    print("\nQuitting WebDriverEDGE...")
    driver.quit()
