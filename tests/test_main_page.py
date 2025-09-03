import pytest
import allure
from data import Addresses, PageItems
from pages.main_page import MainPage


class TestMainPage:

    @allure.title('Проверка точек маршрута')
    @allure.description('Проверяем точки маршрута на карте')
    @pytest.mark.parametrize("starting_address, destination_address", [(Addresses.starting_address, Addresses.destination_address)])
    def test_map_pin_displayed_true(self, driver, starting_address, destination_address):
        main_page = MainPage(driver)
        actual_map_pins = main_page.fill_in_addresses_and_check_pins(starting_address, destination_address)
        assert actual_map_pins == PageItems.number_of_map_pins

    @allure.title('Проверка блока выбора маршрута')
    @allure.description('Проверяем отображение блока выбора маршрута')
    @pytest.mark.parametrize("starting_address, destination_address", [(Addresses.starting_address, Addresses.destination_address)])
    def test_select_trip_type_available(self, driver, starting_address, destination_address):
        main_page = MainPage(driver)
        assert main_page.fill_in_addresses_and_check_page_element(starting_address, destination_address)

    @allure.title('Проверка ввода одинаковых адресов')
    @allure.description('Проверяем при вводе одинаковых адресов стоимость поездки равна 0')
    def test_enter_same_address_twice_returns_0_cost_true(self, driver):
        main_page = MainPage(driver)
        actual_trip_cost = main_page.fill_in_addresses_and_get_trip_cost(Addresses.starting_address, Addresses.starting_address)
        assert actual_trip_cost == PageItems.zero_cost

    @allure.title('Проверка перехода между опциями маршрута')
    @allure.description('Проверяем что при переходе между опциями маршрута меняется стоимость и активная вкладка')
    def test_switch_tabs_changing_trip_cost_true(self, main_page_with_route):
        _, optimal_trip_cost = main_page_with_route.check_optimal_mode_elements()
        element_active, fast_trip_cost = main_page_with_route.check_fast_mode_elements()
        assert element_active and optimal_trip_cost != fast_trip_cost

    @allure.title('Проверка елементов опции Свой')
    @allure.description('Проверяем отображение елементов опции Свой')
    def test_select_custom_mode_all_its_elements_active_true(self, main_page_with_route):
        assert main_page_with_route.check_custom_mode_elements()

    @allure.title('Проверка кнопки заказа опции Быстрый')
    @allure.description('Проверяем оналичие кнопки заказа опции Быстрый')
    def test_when_fast_mode_selected_order_button_displayed_true(self, main_page_with_route):
        assert main_page_with_route.fast_mode_order_button_present()

    @allure.title('Проверка кнопки заказа опции Свой')
    @allure.description('Проверяем оналичие кнопки заказа опции Свой')
    def test_when_custom_mode_selected_book_button_displayed_true(self, main_page_with_route):
        assert main_page_with_route.custom_mode_book_button_present()
        