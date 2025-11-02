from pages.basepage import BasePage
from pages.mainpage import MainPage
import pytest
import time

class TestMenu:
    
    @pytest.mark.smoke
    def test_logomenu(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        BP.find_element(MainPage.LOGOMENU).click()
        #time.sleep(40)
    
    @pytest.mark.smoke
    def test_bayandmanage(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        BP.find_element(MainPage.PURCHASEANDMANAGEMENT).click()
        #time.sleep(40)

        