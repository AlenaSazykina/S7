from pages.basepage import BasePage
from pages.mainpage import MainPage
import pytest
import time

class TestBaseClass:

    @pytest.fixture(autouse=True)
    def setup_test_bp(self,driverChrome):
        self.bp = BasePage(driverChrome,"https://www.s7.ru/ru/")
