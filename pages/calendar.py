"""
Функция выбора числа из календаря
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.basepage import BasePage

"""Продолжить завтра"""
class Calendar(BasePage):
    NEXTMONTHBUTTON = ""
    PREVMONTHBUTTON = ""

    def __init__(self, driver):
        self.driver = driver
    
    def select_date(self, date_str):
        self.driver.find_element(By.XPATH, "DATEFROMFILL")
        
        
    