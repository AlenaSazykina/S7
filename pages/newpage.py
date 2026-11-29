"""Шаблон для нового Page Object.

Порядок добавления новой страницы в проект:

1. Скопируйте этот файл под именем целевой страницы, например
   ``pages/feedbackpage.py``.
2. Переименуйте класс (``class FeedbackPage(BasePage)``) и опишите
   локаторы константами класса — по образцу pages/mainpage.py.
3. Добавьте методы действий с говорящими именами и докстрингами;
   в докстринге укажите ID проверок из чеклиста (например FU-30).
4. В тестах наследуйтесь от TestBaseClass (tests/test_base_class.py)
   и создавайте объект страницы в фикстуре setup_test_bp.

Локаторы с пометкой «TODO: сверить» требуют подтверждения на живом
сайте: DOM у SPA S7 частично обфусцирован (см. README, раздел «Локаторы»).
"""

from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class NewPage(BasePage):
    """Заготовка Page Object новой страницы."""
    # EXAMPLE_ELEMENT = (By.XPATH, "//button[@data-test='...']")
    pass
