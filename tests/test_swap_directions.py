"""
1/ Открытие главной страницы S7
2/ Ввод пунктов отправления (Москва) и назначения (Сочи)
3/ Поменять местами направления
"""

from pages.basepage import BasePage
from pages.mainpage import MainPage
from tests.test_base_class import TestBaseClass
import time
import pytest

class TestSwap:

    @pytest.mark.webtest #IN_WORK
    def test_swap_directions(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        BP.fill_input(MainPage.TO,"Сочи")
        BP.click_element(MainPage.SWAPDIRECTIONS) 
