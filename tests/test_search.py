"""
1/ открытие главной страницы S7, 
2/ ввод пунктов отправления (Москва) и назначения (Сочи), 
3/ выбор даты, 
4/ нажатие кнопки "Найти" 
5/ проверку URL страницы результатов.
"""
from pages.basepage import BasePage
from pages.mainpage import MainPage
import time
import pytest
from selenium.webdriver.support.ui import Select
from selenium.webdriver.remote.webelement import WebElement

class TestSearch:
    
    #@pytest.mark.webtest IN_WORK
    def test_smc(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        #BP.find_element(MainPage.PURCHASE).click()
        #BP.find_element(MainPage.AEROTIKET).click()
        #BP.clear_input(MainPage.FROM)
        #BP.fill_input(MainPage.FROM,"Сочи")
        #select_element = BP.find_element(MainPage.DROPDOWNSOCHI)
        #select_element.selectByVisibleText("Текст опции")
        BP.fill_input(MainPage.TO,"Сочи")
        #BP.find_element(MainPage.DROPDOWNMOSCOW).click()
        BP.find_element(MainPage.DATEFROMFILL).click()
        BP.wait_click_element(MainPage.DATEFROM)
        #BP.find_element(MainPage.RETURNTICKETISNOTREQUIRED).click()
        BP.click_element(MainPage.SEARCH)
        time.sleep(40)
    """
    Пример теста из альтернативного сценария
    1. открытие главной страницы S7, 
    2. ввод пунктов отправления (Москва) и назначения (Сочи), 
    3. нажатие кнопки "Найти" 
    4. проверить наличие алерта
    5. проверить текста алерта 
    """

    @pytest.mark.webtest #COMPLETED
    def test_search_alert(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        BP.fill_input(MainPage.TO,"Сочи")
        BP.click_element(MainPage.SEARCH)
        error_message = BP.find_element(MainPage.ALERT)
        assert error_message.is_displayed()
        expected_text = "Выберите дату вылета туда и обратно"
        assert error_message.text == expected_text
        