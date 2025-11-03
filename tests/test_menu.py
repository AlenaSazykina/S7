from pages.basepage import BasePage
from pages.mainpage import MainPage
from tests.test_base_class import TestBaseClass
import pytest
import time

class TestMenu(TestBaseClass):
    
    @pytest.mark.smoke
    def test_title(self):
        self.bp.go_to_page()
        expect_title_text = "Купить авиабилеты на рейсы S7 Airlines онлайн"
        current_title_text = self.bp.get_title_text(MainPage.TITLE_CONTAINER)
        assert current_title_text == expect_title_text 

    @pytest.mark.smoke
    def test_logomenu(self):
        self.bp.go_to_page()
        self.bp.find_element(MainPage.LOGOMENU).click()
        expected_url = "https://www.s7.ru/ru/"
        current_url = self.bp.get_current_url
        assert current_url == expected_url

    
    @pytest.mark.smoke
    def test_purchaseandmanagement(self):
        self.bp.go_to_page()
        self.bp.find_element(MainPage.PURCHASEANDMANAGEMENT).click()
        #time.sleep(40)

        