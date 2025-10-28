from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class MainPage(BasePage):
    """Класс, описывающий главную страницу."""
    # Локаторы элементов
    TITLE_CONTAINER = (By.CSS_SELECTOR, ".title")
    SIDEBAR_MENU_BUTTON = (By.XPATH,"//button[@title='Открыть меню']")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")

    def get_title_text(self):
        """Получает текст заголовка страницы."""
        return self.find_element(self.TITLE_CONTAINER).text
    
    def click_button(self):
        """Нажимает на кнопку Menu"""
        self.find_element(self.SIDEBAR_MENU_BUTTON).click()

    def logout(self):
        """Выходит из системы."""
        self.find_element(self.SIDEBAR_MENU_BUTTON).click()
        self.find_element(self.LOGOUT_BUTTON).click()
