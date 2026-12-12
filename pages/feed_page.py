import allure
from pages.base_page import BasePage
from data.locators import FeedPageLocators

class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Получить значение счётчика «Выполнено за всё время»')
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step('Получить значение счётчика «Выполнено за сегодня»')
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step('Проверить, что заказ {order_number} отображается в разделе «В работе»')
    def is_order_in_progress(self, order_number):
        method, locator = FeedPageLocators.ORDER_IN_PROGRESS_BY_NUMBER
        formatted_order_number = f"0{order_number}"
        formatted_locator = (method, locator.format(formatted_order_number))
        return self.find_element(formatted_locator).is_displayed()
