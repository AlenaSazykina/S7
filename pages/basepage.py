from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
  
    def __init__(self, driver, base_url):
        """Базовый класс для всех Page Objects.

        Args:
            driver (_type_): Драйвер описан в файле conftest.py
            base_url (str): Базовый url находится в фикстуре в классе TestBaseClass
        """        
        self.driver = driver
        self.base_url = base_url        


    def find_element(self, locator, timeout=10):
        """Ожидает и находит элемент на странице.

        Returns:
            locator (str): Локатор
            timeout (int): Таймаут
        """        
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    def go_to_page(self, url=None):
        """Переходит на страницу с указанными браузерными заголовками.

        Перед навигацией через Chrome DevTools Protocol задает:
          1. User-Agent + Client Hints (Network.setUserAgentOverride) — браузер
             и JS (navigator.userAgent, navigator.userAgentData) видят Chrome 158
             на Linux;
          2. низкоэнтропийные Client Hints sec-ch-ua-* (Network.setExtraHTTPHeaders).

        Примечание: заголовки sec-fetch-* браузер вычисляет сам на сетевом
        уровне (Fetch Metadata), через Network.setExtraHTTPHeaders их
        переопределить нельзя — сервер для перехода по адресу всегда получит
        document/navigate/none. Поэтому здесь они не задаются.

        Args:
            url (str, optional): URL для перехода; по умолчанию — self.base_url.
        """
        target_url = url or self.base_url
        if not target_url:
            raise ValueError("Не задан URL: передайте url в go_to_page() или укажите base_url")

        user_agent = (
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/158.0.0.0 Safari/537.36"
        )

        # 1. Задаем User-Agent и Client Hints (sec-ch-ua-*)
        try:
            self.driver.execute_cdp_cmd(
                "Network.setUserAgentOverride",
                {
                    "userAgent": user_agent,
                    "platform": "Linux",
                    "userAgentMetadata": {
                        "brands": [
                            {"brand": "Chromium", "version": "158"},
                            {"brand": "Not.A/Brand", "version": "24"},
                            {"brand": "Google Chrome", "version": "158"},
                        ],
                        "fullVersionList": [
                            {"brand": "Chromium", "version": "158.0.0.0"},
                            {"brand": "Not.A/Brand", "version": "24.0.0.0"},
                            {"brand": "Google Chrome", "version": "158.0.0.0"},
                        ],
                        "platform": "Linux",
                        "platformVersion": "6.5.0",
                        "architecture": "x86",
                        "model": "",
                        "mobile": False,
                    },
                },
            )

            # 2. Задаем дополнительные заголовки (sec-ch-ua-*).
            # sec-fetch-* не задаем: браузер не позволяет их переопределять.
            self.driver.execute_cdp_cmd(
                "Network.setExtraHTTPHeaders",
                {
                    "headers": {
                        "sec-ch-ua": '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
                        "sec-ch-ua-mobile": "?0",
                        "sec-ch-ua-platform": '"Linux"',
                    }
                },
            )
        except WebDriverException:
            # Драйвер без поддержки CDP (например, Firefox) — открываем страницу
            # без подмены заголовков, чтобы тесты не падали на этом шаге.
            print("WARNING: execute_cdp_cmd недоступен, заголовки браузера не изменены")

        return self.driver.get(target_url)
    
    def wait_click_element(self, locator):
        """Ожидает, пока элемент станет кликабельным, и кликает по нему.
        Args:
            locator (str): Локатор
        """        
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
    
    def click_element(self, locator):
        """Кликает по элементу"""
        element = self.find_element(locator)
        element.click()
    
    def fill_input(self, locator, text):
        """Заполняет текстовое поле."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def clear_input(self, locator):
        """Очищает текстовое поле"""
        element = self.find_element(locator)
        element.clear()
    
    def get_title_text(self, locator):
        """Получает текст заголовка страницы."""
        return self.find_element(locator).text
    
    def get_current_url(self):
        return self.driver.current_url

