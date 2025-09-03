import allure
from locators.locators import Locators
from pages.base_page import BasePage

class OrderTaxiPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Получаем список элементов тарифов')
    def list_of_tarifs(self):
        tariffs = self.get_all_elements(Locators.TARIFF_CARDS_ALL)
        return tariffs

    @allure.step('Получаем список названий тарифов')
    def list_of_tariff_names(self):
        tariff_names = self.get_all_elements(Locators.TARIFF_CARDS_TITLES_ALL)
        titles = []
        for name in tariff_names:
            titles.append(name.text)
        return titles

    @allure.step('Получаем колличество активных тарифов')
    def number_of_active_tariffs(self):
        active_tariffs = 0
        tariffs = self.list_of_tarifs()
        for tariff in tariffs:
            if self.element_active(tariff):
                active_tariffs += 1
        return active_tariffs

    @allure.step('Наводим курсор на иконку i')
    def hover_over_i_icon(self):
        self.hover_over(Locators.ACTIVE_CARD_TOOLTIP_BUTTON)

    @allure.step('Получаем информацию тарифа')
    def get_tariff_info(self, tariff):
        tariff_info = self.get_page_element_text(tariff)
        return tariff_info
    
    @allure.step('Получаем информацию всех тарифов')
    def get_all_tariffs_info(self):
        tariffs_info = []
        tariffs = self.list_of_tarifs()
        for tariff in tariffs:
            self.click_on_a_list_item(tariff)
            self.hover_over_i_icon()
            tariffs_info.append(self.get_tariff_info(Locators.ACTIVE_CARD_TOOLTIP_INFO))
        return tariffs_info
    
    @allure.step('Получаем названия всех дополнительных полей')
    def list_of_additional_fields(self):
        additional_fields = self.get_all_elements(Locators.ORDER_ADDITIONAL_FIELDS_ALL)
        fields = []
        for field in additional_fields:
            fields.append(field.text)
        return fields
    
    @allure.step('Нажимаем на дополнительное меню')
    def click_on_additional_items_menu(self):
        self.click_on_element(Locators.ORDER_ADDITIONAL_FIELD_MENU)

    @allure.step('Добавляем компьютерный столик')
    def add_computer_table(self):
        self.click_on_additional_items_menu()
        self.click_on_element(Locators.ORDER_NOTEBOOK_TABLE_SLIDER)

    @allure.step('Нажимаем кнопку подтвердить заказ')
    def click_on_place_order_button(self):
        self.click_on_element(Locators.BUTTON_PLACE_ORDER)

    @allure.step('Создаем заказ')
    def create_taxi_order(self, tariff):
        self.click_on_element(tariff)
        self.add_computer_table()
        self.click_on_place_order_button()
        