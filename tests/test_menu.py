from pages.basepage import BasePage
from pages.mainpage import MainPage
# from conftest import driverChrome 

class Test_Menu:
    def test_menu(self, driverChrome):
        BP = BasePage(driverChrome,"https://www.s7.ru/ru/")
        BP.go_to_page()
        BP.find_element(MainPage.SIDEBAR_MENU_BUTTON)
        MainPage(driverChrome,"https://www.s7.ru/ru/").click_button

