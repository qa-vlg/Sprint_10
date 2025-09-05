from selenium.webdriver.common.by import By

class Locators:

    # блока выборa маршрута

    STARTING_POINT_INPUT_FIELD = (By.XPATH, ".//input[@id='from']")
    DESTINATION_INPUT_FIELD = (By.XPATH, ".//input[@id='to']")
    MAP_PINS = (By.XPATH, ".//*[contains(@class, 'routerPoints-pane')]/*")
    ROUTE_SELECT_BOX = (By.XPATH, ".//*[contains(@class, 'type-picker shown')]")
    TRIP_COST = (By.XPATH, ".//*[contains(@class, 'results-text')]/div[1]")
    TYPE_OPTIMAL = (By.XPATH, ".//div[contains(@class, 'mode') and text()='Оптимальный']")
    TYPE_FAST = (By.XPATH, ".//div[contains(@class, 'mode') and text()='Быстрый']")
    TYPE_FAST_OPTIONS_TITLES_ALL = (By.XPATH, ".//div[@class='tcard-title']")
    TYPE_CUSTOM = (By.XPATH, ".//div[contains(@class, 'mode') and text()='Свой']")
    TYPE_CUSTOM_OPTIONS_ALL = (By.XPATH, ".//*[contains(@class, 'types-container')]/div")
    TYPE_CUSTOM_DRIVE = (By.XPATH, ".//*[contains(@class, 'type drive')]")

    # tariff cards
    TARIFF_CARDS_ALL = (By.XPATH, ".//div[@class='tariff-cards']/div")
    TARIFF_CARDS_TITLES_ALL = (By.XPATH, ".//div[@class='tariff-cards']//*[@class='tcard-title']")
    TARIFF_CARD_0 = (By.XPATH, ".//div[@class='tcard-title' and text()='Рабочий']")
    TARIFF_CARD_1 = (By.XPATH, ".//div[@class='tcard-title' and text()='Сонный']")
    TARIFF_CARD_2 = (By.XPATH, ".//div[@class='tcard-title' and text()='Отпускной']")
    TARIFF_CARD_3 = (By.XPATH, ".//div[@class='tcard-title' and text()='Разговорчивый']")
    TARIFF_CARD_4 = (By.XPATH, ".//div[@class='tcard-title' and text()='Утешительный']")
    TARIFF_CARD_5 = (By.XPATH, ".//div[@class='tcard-title' and text()='Глянцевый']")

    # active card tooltip and info
    ACTIVE_CARD_TITLE = (By.XPATH, ".//div[@class='tcard active']/div[contains(@class, 'tcard-title')]")
    ACTIVE_CARD_TOOLTIP_BUTTON = (By.XPATH, ".//div[@class='tcard active']/button[contains(@class, 'i-button tcard-i active')]")
    ACTIVE_CARD_TOOLTIP_TITLE = (By.XPATH, ".//div[@class='tcard active']//div[contains(@class, 'i-title')]")
    ACTIVE_CARD_TOOLTIP_INFO = (By.XPATH, ".//div[@class='tcard active']//div[contains(@class, 'i-dPrefix')]")

   # order fields
    ORDER_ADDITIONAL_FIELDS_ALL = (By.XPATH, ".//div[@class='form']/div")
    ORDER_ADDITIONAL_FIELD_PAYMENT = (By.XPATH, ".//*[contains(@class, 'pp-button filled')]//div[contains(@class, 'pp-value-text')]")
    ORDER_ADDITIONAL_FIELD_MENU = (By.XPATH, ".//div[contains(@class, 'reqs-head') and text()='Требования к заказу']")
    ORDER_NOTEBOOK_TABLE_SLIDER = (By.XPATH, ".//*[@class='slider round']")

    
    
    TARIFF_OPTIONS_ALL = (By.XPATH, ".//div[contains(@class, 'types-container')]")
    # При переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв) ???


    # buttons
    BUTTON_ORDER_TAXI = (By.XPATH, ".//button[contains(@class, 'button round') and text()='Вызвать такси']") 
    BUTTON_BOOK = (By.XPATH, ".//button[contains(@class, 'button round') and text()='Забронировать']") 
    BUTTON_PLACE_ORDER = (By.XPATH, ".//div[contains(@class, 'smart-button-wrapper')]")

    # car search/status pop-up
    SEARCH_CAR_POP_UP_BOX = (By.XPATH, ".//div[contains(@class, 'order-body')]")
    SEARCH_CAR_TIMER = (By.XPATH, ".//div[contains(@class, 'order-header-time')]")
    SEARCH_CAR_POP_UP_BOX_TITLE = (By.XPATH, ".//div[contains(@class, 'order-header-title') and text()='Поиск машины']")
    SEARCH_CAR_TITLE = (By.XPATH, ".//div[contains(@class, 'order-header-title') and text()='Поиск машины']")
    SEARCH_WAITING_CAR_TITLE = (By.XPATH, ".//div[contains(@class, 'order-header-title') and text()=' мин. и приедет']")
    SEARCH_CAR_TIMER = (By.XPATH, ".//*[contains(@class, 'order-header-time')]")
    
    
    # car info
    CAR_PLATE_NUMBER = (By.XPATH, ".//div[contains(@class, 'order-number')]/div")
    CAR_TARIFF_LOGO = (By.XPATH, ".//div[contains(@class, 'order-number')]/img[@alt='Car']")

    # driver info
    DRIVER_INFO = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[1]")
    DRIVER_RAITING = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[1]//div[@class='order-btn-rating']")
    DRIVER_AVATAR = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[1]//img")
    DRIVER_NAME = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[1]/*[2]")

    # order cancel
    ORDER_CANCEL_BUTTON = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[2]")

    # order info
    ORDER_INFO_BUTTON = (By.XPATH, ".//div[contains(@class, 'order-buttons')]/*[3]")
    ORDER_INFO_PICK_UP_ADDRESS = (By.XPATH, ".//*[contains(@class, 'order-details shown')]/div[1]/*[2]/div[1]")
    ORDER_INFO_DESTINATION_ADDRESS = (By.XPATH, ".//*[contains(@class, 'order-details shown')]/div[2]/*[2]/div[1]")
    ORDER_INFO_PAYMENT_TYPE = (By.XPATH, ".//*[contains(@class, 'order-details shown')]/div[3]/*[2]/div[1]")
    ORDER_INFO_ACTUAL_COST = (By.XPATH, ".//div[contains(@class, 'o-d-sh') and text()='Стоимость - ']")
    ORDER_INFO_BUTTONS_ALL = (By.XPATH, ".//*[contains(@class, 'order-buttons')]/div/button")