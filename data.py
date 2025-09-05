from locators.locators import Locators

class Addresses:

    starting_address = 'Хамовнический вал, 34'
    destination_address = 'Зубовский бульвар, 37'


class PageItems:

    number_of_map_pins = 2
    zero_cost = 'Авто Бесплатно'
    valid_number_of_active_tariffs = 1
    number_of_order_progress_buttons = 2
    search_car_title = 'Поиск машины'
    car_arriving = 'мин. и приедет'

class PageElements:

    tariffs = ['Рабочий', 'Сонный', 'Отпускной', 'Разговорчивый', 'Утешительный', 'Глянцевый']

    tariffs_info = [
        'Для деловых особ, которых отвлекают', 
        'Для тех, кто не выспался', 
        'Если пришла пора отдохнуть', 
        'Если мысли не выходят из головы', 
        'Если хочется свернуться калачиком', 
        'Если нужно блистать'
        ]
    
    additional_fields_names = ['Телефон', 'Способ оплаты\nНаличные', 'Комментарий водителю...', 'Требования к заказу']

    tariffs_elements = {
        "Рабочий": Locators.TARIFF_CARD_0,
        "Сонный": Locators.TARIFF_CARD_1,
        "Отпускной": Locators.TARIFF_CARD_2,
        "Разговорчивый": Locators.TARIFF_CARD_3,
        "Утешительный": Locators.TARIFF_CARD_4,
        "Глянцевый": Locators.TARIFF_CARD_5
    }
    