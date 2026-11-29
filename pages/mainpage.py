from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class MainPage(BasePage):
    """Класс, описывающий главную страницу.

    Локаторы, помеченные комментарием «TODO: сверить», получены по
    семантике интерфейса s7.ru и требуют подтверждения на живом сайте:
    DOM у SPA S7 частично обфусцирован. Локаторы из исходного проекта
    (data-test, placeholder) сохранены без изменений.
    """
    # Локаторы элементов
    TITLE_CONTAINER = (By.XPATH, "/html/head/title")
    LOGOMENU = (By.XPATH,"//a[@title='S7 Airlines | Купить авиабилеты онлайн']")
    PURCHASEANDMANAGEMENT = (By.XPATH,"//button[@data-test='Purchase and Management']")
    SIDEBAR_MENU_BUTTON = (By.XPATH,"//button[@title='Открыть меню']") #При другом масштабе
    PURCHASE = (By.XPATH,"////li[@class='_25Nj7LXf _1T77MOCn']")
    AEROTIKET = (By.XPATH,"//li[@text='Авиабилеты']")
    FROM = (By.XPATH,"//input[@placeholder='Откуда']")
    TO = (By.XPATH,"//input[@placeholder='Куда']")
    DROPDOWNSOCHI = (By.XPATH,"//aside[@text='Сочи, Россия']")
    DROPDOWNMOSCOW = (By.XPATH,"//aside[@text='Москва, Россия']")
    DATEFROMFILL = (By.XPATH,"//input[@data-test='input_component__input date-range-input ']")
    DATEFROM = (By.XPATH,"//time[@data-test='date_editSearchBlock']")
    #RETURNTICKETISNOTREQUIRED = (By.XPATH,"//*[@id="avia-controls"]/div[5]/div[3]/div/section/div[2]/button")
    DATETOFILL = (By.XPATH,"//input[@data-test='input_component__input date-range-input ']")
    DATETO= (By.XPATH,"")
    SEARCH = (By.XPATH,"//button[@data-test='avia-bot-submit']")
    ALERT = (By.XPATH,'//*[@id="avia-controls"]/div[5]/div[1]/div/span')
    SWAPDIRECTIONS = (By.XPATH,'//*[@id="avia-controls"]/button')
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")

    # ---------- Виджет бронирования: дополнения (чеклист FU-*, UI-*) ----------
    # Переключатель типа маршрута: «Туда-обратно» / «В одну сторону» (FU-07)
    TRIP_TYPE_ROUNDTRIP = (By.XPATH, "//*[self::button or self::label][contains(., 'Туда-обратно')]")
    TRIP_TYPE_ONEWAY = (By.XPATH, "//*[self::button or self::label][contains(., 'В одну сторону')]")
    # Селектор пассажиров и класса обслуживания (FU-11)
    PASSENGERS_SELECTOR = (By.XPATH, "//*[contains(@data-test,'passenger') or contains(@data-test,'Passenger')]")
    PASSENGER_PLUS_ADULTS = (By.XPATH, "//*[contains(@data-test,'passenger')]//button[contains(@data-test,'adult')][last()]")
    # Молодёжный тариф (FU-12)
    YOUTH_CHECKBOX = (By.XPATH, "//label[contains(., 'Молодёжный')]")
    # Подсказки автодополнения городов (FU-02, FU-03, FU-05)
    SUGGESTION_ITEMS = (By.XPATH, "//*[contains(@data-test,'suggest') or contains(@class,'dropdown')]//li | //ul[contains(@class,'suggest')]//li")
    # Сообщения валидации виджета (FU-14, UI-12)
    WIDGET_VALIDATION_ERRORS = (By.XPATH, "//*[@id='avia-controls']//*[contains(@class,'error') or contains(@class,'invalid') or @role='alert']")

    # ---------- Шапка и меню (FU-23, FU-24, FU-36) ----------
    HEADER_LINKS = (By.XPATH, "//header//a[normalize-space(@href)]")
    LANGUAGE_SWITCH = (By.XPATH, "//*[self::a or self::button][contains(@href,'/en/') or contains(., 'EN') or contains(@lang,'en')][1]")  # TODO: сверить

    # ---------- Блок направлений «Куда ещё летаем» (FU-29) ----------
    DIRECTIONS_LINKS = (By.XPATH, "//a[contains(@href,'/routes/') or contains(@href,'/ru/pages/')]")

    # ---------- Футер (FU-32..FU-35, SEC-*, SEO-*) ----------
    FOOTER_LINKS = (By.CSS_SELECTOR, "footer a[href], .footer a[href]")
    TEL_LINKS = (By.CSS_SELECTOR, "a[href^='tel:']")
    APP_LINKS = (By.CSS_SELECTOR, "a[href*='apps.apple.com'], a[href*='play.google.com']")
    SOCIAL_LINKS = (By.CSS_SELECTOR, "footer a[href*='vk.com'], footer a[href*='t.me'], footer a[href*='ok.ru'], footer a[href*='youtube.com']")
    SUBSCRIBE_INPUT = (By.CSS_SELECTOR, "input[type='email']")  # TODO: сверить
    SUBSCRIBE_BUTTON = (By.XPATH, "//button[@type='submit' or contains(., 'Подпис')]")

    # ---------- Изображения и заголовки (UI-18, A11-01, A11-04) ----------
    IMAGES = (By.CSS_SELECTOR, "img")
    HEADINGS = (By.CSS_SELECTOR, "h1, h2, h3, h4, h5, h6")
    H1 = (By.CSS_SELECTOR, "h1")

    def get_title_text(self):
        """Получает текст заголовка страницы."""
        return self.find_element(self.TITLE_CONTAINER).text

    def click_button(self):
        """Нажимает на кнопку Menu"""
        self.find_element(self.LOGOMENU).click()

    def logout(self):
        """Выходит из системы."""
        self.find_element(self.SIDEBAR_MENU_BUTTON).click()
        self.find_element(self.LOGOUT_BUTTON).click()

    # ---------- Методы виджета бронирования ----------

    def fill_from_city(self, city):
        """Вводит город вылета (FU-02, FU-06)."""
        self.fill_input(self.FROM, city)

    def fill_to_city(self, city):
        """Вводит город прилёта (FU-03, FU-05)."""
        self.fill_input(self.TO, city)

    def get_suggestions(self):
        """Возвращает подсказки автодополнения (FU-02, FU-03, FU-05)."""
        return self.get_elements(self.SUGGESTION_ITEMS, timeout=5)

    def swap_directions(self):
        """Меняет местами города вылета и прилёта (FU-08)."""
        self.click_element(self.SWAPDIRECTIONS)

    def set_trip_type_oneway(self):
        """Переключает виджет в режим «В одну сторону» (FU-07)."""
        self.wait_click_element(self.TRIP_TYPE_ONEWAY)

    def set_trip_type_roundtrip(self):
        """Переключает виджет в режим «Туда-обратно» (FU-07)."""
        self.wait_click_element(self.TRIP_TYPE_ROUNDTRIP)

    def submit_search(self):
        """Нажимает кнопку поиска билетов (FU-13, FU-14)."""
        self.click_element(self.SEARCH)

    def get_alert_text(self):
        """Возвращает текст алерта/ошибки виджета (FU-14)."""
        return self.get_element_text(self.ALERT, timeout=5)

    def get_validation_error_texts(self):
        """Возвращает тексты сообщений валидации виджета (UI-12)."""
        return [el.text for el in self.get_elements(self.WIDGET_VALIDATION_ERRORS, timeout=5) if el.text.strip()]

    # ---------- Футер и ссылки ----------

    def get_footer_hrefs(self):
        """Возвращает все ссылки футера (SEO-08, FU-33, FU-35)."""
        return [el.get_attribute("href") for el in self.get_elements(self.FOOTER_LINKS)]

    def get_tel_hrefs(self):
        """Возвращает ссылки tel: контакт-центра (FU-34, MW-12)."""
        return [el.get_attribute("href") for el in self.get_elements(self.TEL_LINKS)]

    def get_app_store_hrefs(self):
        """Возвращает ссылки на мобильное приложение (FU-33)."""
        return [el.get_attribute("href") for el in self.get_elements(self.APP_LINKS)]

    def get_social_hrefs(self):
        """Возвращает ссылки на социальные сети (FU-35)."""
        return [el.get_attribute("href") for el in self.get_elements(self.SOCIAL_LINKS)]

    def subscribe_by_email(self, email):
        """Вводит email в форму подписки (FU-32). Только валидация, не отправка."""
        self.fill_input(self.SUBSCRIBE_INPUT, email)
        return self.execute_js(
            "const el = document.querySelector(\"input[type='email']\");"
            "return el ? el.checkValidity() : null;")

    # ---------- Доступность и контент ----------

    def get_headings_levels(self):
        """Возвращает список уровней заголовков h1..h6 по порядку DOM (A11-01)."""
        levels = self.execute_js(
            "return Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6'))"
            ".map(h => Number(h.tagName[1]));")
        return levels or []

    def get_images_without_alt(self):
        """Возвращает img без атрибута alt (A11-04)."""
        return self.execute_js(
            "return Array.from(document.querySelectorAll('img'))"
            ".filter(i => !i.hasAttribute('alt')).map(i => i.src);")

    def get_inputs_without_label(self):
        """Возвращает видимые input/select/textarea без метки (A11-06).

        Меткой считается label[for], родительский label или aria-label.
        """
        return self.execute_js(
            "const out = [];"
            "document.querySelectorAll('input:not([type=hidden]),select,textarea')"
            ".forEach(el => {"
            "  if (!el.offsetParent) return;"
            "  const id = el.id;"
            "  const hasLabel = (id && document.querySelector(`label[for=\"${id}\"]`))"
            "    || el.closest('label') || el.getAttribute('aria-label')"
            "    || el.getAttribute('aria-labelledby') || el.placeholder"
            "    || el.getAttribute('title');"
            "  if (!hasLabel) out.push(el.name || el.id || el.type);"
            "});"
            "return out;")
