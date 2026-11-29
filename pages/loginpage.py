from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class LoginPage(BasePage):
    """Класс, описывающий страницу входа.

    Локаторы унаследованы из исходного проекта; перед прогоном FU-25..FU-28
    сверить с актуальным DOM формы входа S7 Priority.
    """
    # Локаторы элементов
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    # Ссылка восстановления пароля (FU-27)
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(., 'Забыли пароль')]")
    # Восстановленный пароль вводится в поле видимого текста? (SEC-05)
    SHOW_PASSWORD_TOGGLE = (By.XPATH, "//button[contains(@aria-label,'пароль') or contains(@title,'пароль')]")  # TODO: сверить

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

    def get_password_field_type(self):
        """Возвращает атрибут type поля пароля (SEC-05)."""
        return self.get_attribute(self.PASSWORD_INPUT, "type")

    def login(self, username, password):
        """Выполняет полный сценарий входа."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
