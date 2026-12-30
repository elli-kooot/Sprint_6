import allure


from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):
    
    RENT_OPTIONS = {
        'сутки': OrderPageLocators.RENT_1DAY,
        'двое суток': OrderPageLocators.RENT_2DAYS,
        'трое суток': OrderPageLocators.RENT_3DAYS,
        'четверо суток': OrderPageLocators.RENT_4DAYS,
        'пятеро суток': OrderPageLocators.RENT_5DAYS,
        'шестеро суток': OrderPageLocators.RENT_6DAYS,
        'семеро суток': OrderPageLocators.RENT_7DAYS
    }

    @allure.step("Заполнить данные пользователя: имя, фамилия, адрес, метро, телефон")
    def order(self, fname, sname, address, metro, phone):
        self.send_keys_to_element(OrderPageLocators.FIELD_FNAME, fname)
        self.send_keys_to_element(OrderPageLocators.FIELD_SNAME, sname)
        self.send_keys_to_element(OrderPageLocators.FIELD_ADDRESS, address)
        self.send_keys_to_element(OrderPageLocators.FIELD_METRO, metro)

        self.send_keys_to_element(OrderPageLocators.FIELD_PHONE, phone)
        self.click_element_with_wait(OrderPageLocators.BUTTON_NEXT)


    @allure.step("Ввести данные: дата, срок аренды, цвет самоката, комементарий для курьера")
    def about_order(self, date, rent_period, color, comment):
        self.send_keys_to_element(OrderPageLocators.DATE_PIKER, date) # дата доставки
        self.send_keys_to_element(OrderPageLocators.FIELD_RENT_CLOSE, rent_period) # срок аренды
        self.click_element_with_wait(OrderPageLocators.FIELD_RENT_CLOSE) # открыть список сроков аренды

        rent_locator = self.RENT_OPTIONS[rent_period] # выбрать срок аренды
        self.click_element_with_wait(rent_locator)

        # выбрать цвет самоката
        if color == 'black':
            self.click_element_with_wait(OrderPageLocators.CHECKBOX_BLACK)
        elif color == 'grey':
            self.click_element_with_wait(OrderPageLocators.CHECKBOX_GREY)

        self.send_keys_to_element(OrderPageLocators.FIELD_COMMENT, comment) # ввести комментарий
        self.click_element_with_wait(OrderPageLocators.BUTTON_ORDER_DOWN) # нажать Заказать

    @allure.step("Подтвердить оформление заказа")
    def confirm_order(self):
        self.click_element_with_wait(OrderPageLocators.BUTTON_YES)

# тут пока вопрос, нет локатора для успеха
    @allure.step("Проверить успешное оформление заказа")
    def get_success_message(self):
        return self.get_text_from_element(OrderPageLocators.SUCCESS_MESSAGE) 