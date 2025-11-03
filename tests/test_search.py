"""
1/ открытие главной страницы S7, 
2/ ввод пунктов отправления (Москва) и назначения (Сочи), 
3/ выбор даты, 
4/ нажатие кнопки "Найти" 
5/ проверку URL страницы результатов.
"""
from pages.mainpage import MainPage
from tests.test_base_class import TestBaseClass
import time
import pytest
from selenium.webdriver.support.ui import Select
from selenium.webdriver.remote.webelement import WebElement

class TestSearch(TestBaseClass):
    
    #@pytest.mark.webtest IN_WORK
    def test_smc(self):
        self.bp.go_to_page()
        self.bp.fill_input(MainPage.TO,"Сочи")
        #BP.find_element(MainPage.DROPDOWNMOSCOW).click()
        self.bp.find_element(MainPage.DATEFROMFILL).click()
        self.bp.wait_click_element(MainPage.DATEFROM)
        #BP.find_element(MainPage.RETURNTICKETISNOTREQUIRED).click()
        self.bp.click_element(MainPage.SEARCH)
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
    def test_search_alert(self):
        self.bp.go_to_page()
        self.bp.fill_input(MainPage.TO,"Сочи")
        self.bp.click_element(MainPage.SEARCH)
        error_message = self.bp.find_element(MainPage.ALERT)
        assert error_message.is_displayed()
        expected_text = "Выберите дату вылета туда и обратно"
        assert error_message.text == expected_text
        