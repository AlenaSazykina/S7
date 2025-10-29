from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class MainPage(BasePage):
    """Класс, описывающий главную страницу."""
    # Локаторы элементов
    TITLE_CONTAINER = (By.CSS_SELECTOR, ".title")
    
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
    DATETO= (By.XPATH,"//time[@datetime='Fri Oct 31 2025 20:53:02 GMT+0300 (Москва, стандартное время)']")
    SEARCH = (By.XPATH,"//button[@data-test='avia-bot-submit']")
    ALERT = (By.XPATH,'//*[@id="avia-controls"]/div[5]/div[1]/div/span')
    SWAPDIRECTIONS = (By.XPATH,'//*[@id="avia-controls"]/button')

    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")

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
