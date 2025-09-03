import allure
from locators.locators import Locators
from pages.base_page import BasePage


class OrderProgressPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Получаем элементы окна поиска машины: заголовок, таймер, доступные кнопки')
    def confirm_car_search_in_progress_info(self):
        self.wait_for_element_to_be_present(Locators.SEARCH_CAR_TIMER)
        title = self.get_page_element_text(Locators.SEARCH_CAR_POP_UP_BOX_TITLE)
        timer_present = self.element_is_present(Locators.SEARCH_CAR_TIMER)
        order_options = self.get_all_elements(Locators.ORDER_INFO_BUTTONS_ALL)
        return title, timer_present, len(order_options)
    
    @allure.step('Ждем пока закончится время поиска машины')
    def wait_for_timer_to_finish(self):
        self.wait_for_element_to_be_present(Locators.SEARCH_CAR_TIMER)
        self.wait_for_placeholder_refresh(Locators.SEARCH_CAR_TITLE, 'Поиск машины')

    @allure.step('Получаем информацию о машине: номер, тариф')
    def confirm_car_info(self):
        car_plate = self.get_page_element_text(Locators.CAR_PLATE_NUMBER)
        return len(car_plate) == 8 and self.element_is_present(Locators.CAR_TARIFF_LOGO)
    
    @allure.step('Получаем информацию о водителе: имя, райтинг, аватар')
    def confirm_driver_info(self):
        driver_name = self.get_page_element_text(Locators.DRIVER_NAME)
        driver_rating = self.get_page_element_text(Locators.DRIVER_RAITING)
        order_options = self.get_all_elements(Locators.ORDER_INFO_BUTTONS_ALL)
        return (bool(driver_name) and bool(driver_rating) and self.element_is_present(Locators.DRIVER_AVATAR))

    @allure.step('Получаем заголовок подтвержденного заказа')
    def get_confirmed_order_info(self):
        title = self.get_page_element_text(Locators.SEARCH_WAITING_CAR_TITLE)
        return title

    @allure.step('Нажимаем кнопку информации о заказе')
    def click_on_trip_info(self):
        self.click_on_element(Locators.ORDER_INFO_BUTTON)

    @allure.step('Получаем информацию о стоимости поездки')
    def confirm_trip_cost(self):
        self.click_on_trip_info()
        trip_price = self.get_page_element_text(Locators.ORDER_INFO_ACTUAL_COST)
        trip_price_formated = self.get_trip_cost(trip_price)
        return trip_price_formated
    
    @allure.step('Нажимаем кнопку отмены')
    def click_on_cancel_button(self):
        self.click_on_element(Locators.ORDER_CANCEL_BUTTON)

    @allure.step('Отменяем заказ')
    def cancel_trip(self):
        self.click_on_cancel_button()
        return self.element_not_present(Locators.SEARCH_CAR_POP_UP_BOX)
    