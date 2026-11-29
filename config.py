"""Общие настройки проекта автотестов S7 Airlines.

Базовый URL и параметры окружения вынесены сюда
"""

import os

# Базовый URL проверяемого сайта.
BASE_URL = os.environ.get("S7_BASE_URL", "https://www.s7.ru/")

# Вьюпорты для эмуляции мобильных устройств (см. conftest.driverChromeMobile)
MOBILE_VIEWPORT = {"width": 375, "height": 667, "pixelRatio": 3}
TABLET_VIEWPORT = {"width": 768, "height": 1024, "pixelRatio": 2}

# Минимальный размер тач-цели на мобильном вебе, px (чеклист MW-07)
TOUCH_TARGET_MIN_PX = 44

# Допуск для тач-целей: элементы меньше 40px считаются нарушением,
# 40-44px — предупреждением (не падаем, пишем в лог)
TOUCH_TARGET_HARD_MIN_PX = 40

# Пороговые значения производительности (чеклист PF-01..PF-05)
MAX_TTFB_MS = 800          # PF-04: время до первого байта
MAX_PAGE_WEIGHT_MB = 3.0   # PF-05: вес главной страницы
MAX_PAGE_REQUESTS = 100    # PF-05: количество запросов

# Тестовые данные для виджета бронирования
TEST_DATA = {
    "from_city": "Москва",
    "to_city": "Сочи",
    "to_city_alt": "Санкт-Петербург",
    "unknown_city": "Мксвв",
    "adults": 1,
    "youth_email": "qa-check@example.com",   # для валидации форм (не отправляем на прод)
    "invalid_email": "not-an-email",
    "booking_code": "XXXXXX",                # несуществующий код брони
    "passenger_lastname": "Тестов",
    "flight_number": "S7 25",
}
