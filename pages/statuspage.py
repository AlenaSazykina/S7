"""Страницы проверки статуса рейса и онлайн-табло.

Чеклист FU-16..FU-19: вкладка «Статус рейса» виджета и страница
«Табло рейсов» (https://www.s7.ru/ru/info/tablo).
"""
from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class StatusPage(BasePage):
    """Вкладка «Статус рейса» и онлайн-табло S7 Airlines."""
    # Вкладка «Статус рейса» в виджете бронирования (FU-16)
    STATUS_TAB = (By.XPATH, "//*[self::button or self::a][contains(., 'Статус рейса')][1]")  # TODO: сверить
    # Форма статуса: поиск по номеру рейса (FU-17)
    FLIGHT_NUMBER_INPUT = (By.XPATH, "//input[contains(@placeholder,'рейс') or contains(@data-test,'flight')]")  # TODO: сверить
    # Форма статуса: поля направления и даты (FU-18)
    STATUS_FROM = (By.XPATH, "//input[@placeholder='Откуда']")
    STATUS_TO = (By.XPATH, "//input[@placeholder='Куда']")
    STATUS_DATE = (By.XPATH, "//input[contains(@data-test,'date') or @type='date']")  # TODO: сверить
    # Кнопка «Показать» на онлайн-табло (FU-19)
    SHOW_BUTTON = (By.XPATH, "//button[contains(., 'Показать')][1]")
    # Результаты: строки табло/список рейсов
    FLIGHT_ROWS = (By.XPATH, "//*[contains(@data-test,'flight-row') or contains(@class,'flight')]")  # TODO: сверить

    TABLO_PATH = "ru/info/tablo"  # FU-19

    def open_tablo(self):
        """Открывает страницу «Табло рейсов» (FU-19)."""
        self.go_to_page()
        self.driver.get(self.base_url.rstrip("/") + "/" + self.TABLO_PATH)

    def open_status_tab(self):
        """Переключает виджет на вкладку «Статус рейса» (FU-16)."""
        self.wait_click_element(self.STATUS_TAB)

    def search_by_flight_number(self, flight_number):
        """Ищет статус рейса по номеру, например 'S7 25' (FU-17)."""
        self.fill_input(self.FLIGHT_NUMBER_INPUT, flight_number)
        self.submit_status_form()

    def search_by_direction(self, from_city, to_city):
        """Ищет рейсы по направлению и дате (FU-18)."""
        self.fill_input(self.STATUS_FROM, from_city)
        self.fill_input(self.STATUS_TO, to_city)
        self.submit_status_form()

    def submit_status_form(self):
        """Отправляет форму статуса/табло (кнопка «Показать»)."""
        self.click_element(self.SHOW_BUTTON)

    def get_flight_rows_count(self):
        """Количество строк рейсов в результатах."""
        return len(self.get_elements(self.FLIGHT_ROWS, timeout=10))
