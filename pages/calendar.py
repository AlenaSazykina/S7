"""Функция выбора числа из календаря.

Реализация выбора дат в виджете бронирования (чеклист FU-09, FU-10, UI-09).
"""
from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class Calendar(BasePage):
    """Класс, описывающий календарь виджета бронирования.

    Локаторы календаря помечены «TODO: сверить» — DOM календаря
    генерируется динамически и требует подтверждения на живом сайте.
    """
    # Открытие календаря — клик по полю дат виджета
    DATE_INPUT = (By.XPATH, "//input[@data-test='input_component__input date-range-input ']")
    # Заголовок месяца внутри календаря, например «Ноябрь 2026»
    MONTH_TITLE = (By.XPATH, "//*[contains(@data-test,'month') or contains(@class,'month')][1]")  # TODO: сверить
    # Кнопки перелистывания месяцев
    NEXTMONTHBUTTON = (By.XPATH, "//button[@aria-label='Следующий месяц' or contains(@aria-label,'next')]")  # TODO: сверить
    PREVMONTHBUTTON = (By.XPATH, "//button[@aria-label='Предыдущий месяц' or contains(@aria-label,'prev')]")  # TODO: сверить
    # Все доступные дни текущего месяца
    AVAILABLE_DAYS = (By.XPATH, "//td[@data-date and not(contains(@class,'disabled'))] | //*[@data-test='calendar-day' and not(contains(@class,'disabled'))]")  # TODO: сверить
    # Шапка календаря с днями недели (для проверки локали, UI-09)
    WEEKDAY_HEADERS = (By.XPATH, "//*[contains(@class,'week')]//*[contains(@class,'day-name')]")  # TODO: сверить

    def open_calendar(self):
        """Открывает календарь кликом по полю дат."""
        self.click_element(self.DATE_INPUT)

    def get_month_title(self):
        """Возвращает заголовок текущего месяца в календаре."""
        return self.get_element_text(self.MONTH_TITLE, timeout=5)

    def click_next_month(self):
        """Перелистывает календарь на месяц вперёд."""
        self.wait_click_element(self.NEXTMONTHBUTTON)

    def click_prev_month(self):
        """Перелистывает календарь на месяц назад."""
        self.wait_click_element(self.PREVMONTHBUTTON)

    def has_prev_month_button(self):
        """Кнопка «предыдущий месяц» недоступна на текущем месяце (FU-09)."""
        return self.is_element_present(self.PREVMONTHBUTTON, timeout=3)

    def get_available_days_count(self):
        """Количество доступных для выбора дней."""
        return len(self.get_elements(self.AVAILABLE_DAYS))

    def get_weekday_headers(self):
        """Возвращает названия дней недели из шапки календаря (UI-09)."""
        return [el.text for el in self.get_elements(self.WEEKDAY_HEADERS) if el.text.strip()]

    def select_date(self, day):
        """Выбирает число в текущем месяце.

        Args:
            day (int): День месяца (1..31).
        """
        locator = (By.XPATH, f"//*[@data-date and contains(., '{day}')][1]")  # TODO: сверить
        self.wait_click_element(locator)
