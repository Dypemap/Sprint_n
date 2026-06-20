BASE_URL = "https://qa-routes.education-services.ru/"

ADDRESS_FROM = "Хамовнический вал, 34"
ADDRESS_TO = "Зубовский бульвар, 37"

ROUTE_MODE_OPTIMAL = "Оптимальный"
ROUTE_MODE_FAST = "Быстрый"
ROUTE_MODE_CUSTOM = "Свой"

TRANSPORT_CAR = 0
TRANSPORT_WALK = 1
TRANSPORT_TAXI = 2
TRANSPORT_BIKE = 3
TRANSPORT_SCOOTER = 4
TRANSPORT_DRIVE = 5

TARIFF_WORK = "Рабочий"
TARIFF_SLEEPY = "Сонный"
TARIFF_VACATION = "Отпускной"
TARIFF_TALKATIVE = "Разговорчивый"
TARIFF_COMFORTING = "Утешительный"
TARIFF_GLOSSY = "Глянцевый"

TARIFF_DESCRIPTIONS = {
    TARIFF_WORK: "Для деловых особ, которых отвлекают",
    TARIFF_SLEEPY: "Для тех, кто не выспался",
    TARIFF_VACATION: "Если пришла пора отдохнуть",
    TARIFF_TALKATIVE: "Если мысли не выходят из головы",
    TARIFF_COMFORTING: "Если хочется свернуться калачиком",
    TARIFF_GLOSSY: "Если нужно блистать",
}

TARIFFS_WITH_SWAPPED_DESCRIPTIONS = {TARIFF_SLEEPY, TARIFF_TALKATIVE}

SAME_ADDRESS_ROUTE_COST = "Авто Бесплатно"
SAME_ADDRESS_ROUTE_DURATION = "В пути 0 мин."

ORDER_BUTTON_CALL_TAXI = "Вызвать такси"
ORDER_BUTTON_BOOK = "Забронировать"
ORDER_BUTTON_PLACE_ORDER = "Ввести номер и заказать"

FORM_FIELD_PHONE = "Телефон"
FORM_FIELD_PAYMENT = "Способ оплаты"
FORM_FIELD_COMMENT = "Комментарий водителю"
FORM_FIELD_REQUIREMENTS = "Требования к заказу"

REQUIREMENT_LAPTOP_TABLE = "Столик для ноутбука"

SEARCH_CAR_TITLE = "Поиск машины"
ORDER_COMPLETED_TITLE_PART = "мин. и приедет"

DETAIL_PICKUP_ADDRESS = "Адрес подачи"
DETAIL_DESTINATION_ADDRESS = "Адрес назначения"
DETAIL_PAYMENT_METHOD = "Способ оплаты"
DETAIL_TRIP_INFO = "Еще про поездку"
DETAIL_COST = "Стоимость"

PHONE_NUMBER = "9991234567"
SMS_CODE = "1111"

MAP_POINTS_COUNT = 2
TARIFFS_COUNT = 6

DEFAULT_TIMEOUT = 20
ORDER_SEARCH_TIMEOUT = 60
