import allure
from pages.base_page import BasePage
from data.locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Кликнуть на кнопку «Конструктор»')
    def click_constructor_button(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликнуть на кнопку «Лента Заказов»')
    def click_order_feed_button(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Кликнуть по ингредиенту')
    def click_ingredient(self):
        self.click(MainPageLocators.BUN_INGREDIENT)

    @allure.step('Проверить, что открылось окно «Детали ингредиента»')
    def is_ingredient_details_visible(self):
        return self.wait_for_element_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE).is_displayed()

    @allure.step('Закрыть модальное окно по крестику')
    def close_modal(self):
        self.click(MainPageLocators.INGREDIENT_CLOSE_BUTTON)
        self.wait_for_element_invisible(MainPageLocators.INGREDIENT_CLOSE_BUTTON)

    @allure.step('Проверить, что окно «Детали ингредиента» закрылось')
    def is_ingredient_details_closed(self):
        return self.wait_for_element_invisible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step('Перетащить ингредиент-булку в корзину конструктора')
    def add_ingredient_to_basket(self):
        self.drag_and_drop(MainPageLocators.BUN_INGREDIENT, MainPageLocators.BASKET_DROP_AREA)

    @allure.step('Перетащить ингредиент-соус в корзину конструктора')
    def add_ingredient_sauce_to_basket(self):
        self.drag_and_drop(MainPageLocators.SAUCE_INGREDIENT, MainPageLocators.BASKET_DROP_AREA)

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter(self):
        return int(self.get_text(MainPageLocators.BUN_COUNTER))

    @allure.step('Нажать кнопку «Оформить заказ»')
    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    @allure.step('Оформить заказ и получить его номер')
    def make_order_and_get_number(self):
        self.add_ingredient_to_basket()
        self.add_ingredient_sauce_to_basket()
        self.click_order_button()
        self.wait_for_text_not_to_be(MainPageLocators.ORDER_NUMBER_IN_MODAL, "9999")
        order_number = self.get_text(MainPageLocators.REAL_ORDER_NUMBER_IN_MODAL).strip()
        self.close_modal()
        return order_number
