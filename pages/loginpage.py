from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class LoginPage(BasePage):
    """Класс, описывающий страницу входа."""
    # Локаторы элементов
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def enter_username(self, username):
        """Вводит имя пользователя."""
        self.find_element(self.USERNAME_INPUT).send_keys(username)

    def enter_password(self, password):
        """Вводит пароль."""
        self.find_element(self.PASSWORD_INPUT).send_keys(password)

    def click_login_button(self):
        """Нажимает на кнопку входа."""
        self.find_element(self.LOGIN_BUTTON).click()

    def get_error_message(self):
        """Получает текст сообщения об ошибке."""
        return self.find_element(self.ERROR_MESSAGE).text

    def login(self, username, password):
        """Выполняет полный сценарий входа."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
