import allure
from locators.locators import Locators
from pages.base_page import BasePage

class MainPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Заполняем адрес начала маршрута')
    def fill_in_starting_address(self, address):
        self.enter_text(Locators.STARTING_POINT_INPUT_FIELD, address)

    @allure.step('Заполняем адрес назначения')
    def fill_in_destination_address(self, address):
        self.enter_text(Locators.DESTINATION_INPUT_FIELD, address)

    @allure.step('Получаем точки маршрута на карте')
    def get_map_pins(self):
        map_pins = self.get_all_elements(Locators.MAP_PINS)
        return map_pins
    
    @allure.step('Заполняем оба адреса')
    def fill_in_addresses(self, starting_address, destination_address):
        self.fill_in_starting_address(starting_address)
        self.fill_in_destination_address(destination_address)

    @allure.step('Заполняем оба адреса и получаем точки маршрута на карте')
    def fill_in_addresses_and_check_pins(self, starting_address, destination_address):
        self.fill_in_starting_address(starting_address)
        self.fill_in_destination_address(destination_address)
        return len(self.get_map_pins())
    
    @allure.step('Заполняем оба адреса и получаем стоимость поездки')
    def fill_in_addresses_and_get_trip_cost_formated(self, starting_address, destination_address):
        self.fill_in_starting_address(starting_address)
        self.fill_in_destination_address(destination_address)
        trip_cost = self.get_page_element_text(Locators.TRIP_COST)
        trip_cost_formated = self.get_trip_cost(trip_cost)
        return trip_cost_formated
    
    @allure.step('Получаем стоимость поездки')
    def get_trip_cost_formated(self):
        trip_cost = self.get_page_element_text(Locators.TRIP_COST)
        trip_cost_formated = self.get_trip_cost(trip_cost)
        return trip_cost_formated
    
    @allure.step('Получаем стоимость поездки без форматирования')
    def fill_in_addresses_and_get_trip_cost(self, starting_address, destination_address):
        self.fill_in_starting_address(starting_address)
        self.fill_in_destination_address(destination_address)
        trip_cost = self.get_page_element_text(Locators.TRIP_COST)
        return trip_cost
    
    @allure.step('Заполняем оба адреса и получаем елемент выбора маршрута')
    def fill_in_addresses_and_check_page_element(self, starting_address, destination_address):
        self.fill_in_starting_address(starting_address)
        self.fill_in_destination_address(destination_address)
        return self.element_is_present(Locators.ROUTE_SELECT_BOX)
    
    @allure.step('Выбираем режим Оптимальный')
    def select_optimal_mode(self):
        self.click_on_element(Locators.TYPE_OPTIMAL)
    
    @allure.step('Выбираем режим Быстрый')
    def select_fast_mode(self):
        self.click_on_element(Locators.TYPE_FAST)
    
    @allure.step('Выбираем режим Свой')
    def select_custom_mode(self):
        self.click_on_element(Locators.TYPE_CUSTOM)

    @allure.step('Выбираем опцию Драйв режима Быстрый')
    def select_custom_mode_drive(self):
        self.click_on_element(Locators.TYPE_CUSTOM_DRIVE)
    
    @allure.step('Получаем элементы режима Оптимальный')
    def check_optimal_mode_elements(self):
        self.select_optimal_mode()
        trip_cost = self.get_page_element_text(Locators.TRIP_COST)
        trip_cost_formated = self.get_trip_cost(trip_cost)
        return self.is_element_active(Locators.TYPE_OPTIMAL), int(trip_cost_formated)
    
    @allure.step('Получаем элементы режима Быстрый')
    def check_fast_mode_elements(self):
        self.select_fast_mode()
        trip_cost = self.get_page_element_text(Locators.TRIP_COST)
        trip_cost_formated = self.get_trip_cost(trip_cost)
        return self.is_element_active(Locators.TYPE_FAST), int(trip_cost_formated)
    
    @allure.step('Получаем кнопку заказа режима Быстрый')
    def fast_mode_order_button_present(self):
        self.select_custom_mode()
        return self.element_is_present(Locators.BUTTON_ORDER_TAXI)
    
    @allure.step('Получаем элементы режима Свой')
    def check_custom_mode_elements(self):
        self.select_custom_mode()
        travel_options = self.get_all_elements(Locators.TYPE_CUSTOM_OPTIONS_ALL)
        return (self.is_element_active(Locators.TYPE_CUSTOM) and self.all_elements_active(travel_options))
    
    @allure.step('Получаем кнопку заказа режима Свой в опци Драйв')
    def custom_mode_book_button_present(self):
        self.select_custom_mode()
        self.select_custom_mode_drive()
        return self.element_is_present(Locators.BUTTON_BOOK)
    
    @allure.step('Нажимаем кномпу заказа в режиме Быстрый')
    def click_on_order_taxi_button(self):
        self.click_on_element(Locators.BUTTON_ORDER_TAXI)
