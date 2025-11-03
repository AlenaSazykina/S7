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
    def go_to_page(self):
        """Переходит на страницу."""        
        return self.driver.get(self.base_url)
    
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

