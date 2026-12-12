import allure
import pytest

@allure.epic('Учебный сервис Stellar Burgers')
@allure.feature('Лента Заказов')
@allure.story('Основная функциональность')
@pytest.mark.usefixtures('login_user')
class TestOrderFeed:
    @allure.title('При создании нового заказа счётчик «Выполнено за всё время» увеличивается')
    def test_total_orders_counter_increases(self, main_page, feed_page):
        main_page.click_order_feed_button()
        total_before = feed_page.get_total_orders_count()

        main_page.click_constructor_button()
        main_page.make_order_and_get_number()

        main_page.click_order_feed_button()
        total_after = feed_page.get_total_orders_count()

        with allure.step('Проверяем увеличение счётчика заказов за всё время'):
            assert total_after > total_before

    @allure.title('При создании нового заказа счётчик «Выполнено за сегодня» увеличивается')
    def test_today_orders_counter_increases(self, main_page, feed_page):
        main_page.click_order_feed_button()
        today_before = feed_page.get_today_orders_count()

        main_page.click_constructor_button()
        main_page.make_order_and_get_number()

        main_page.click_order_feed_button()
        today_after = feed_page.get_today_orders_count()

        with allure.step('Проверяем увеличение счётчика заказов за сегодня'):
            assert today_after > today_before

    @allure.title('После оформления заказа его номер появляется в разделе «В работе»')
    def test_new_order_appears_in_progress(self, main_page, feed_page):
        order_number = main_page.make_order_and_get_number()
        main_page.click_order_feed_button()

        with allure.step('Проверяем, что номер заказа появился в разделе «В работе»'):
            assert feed_page.is_order_in_progress(order_number)
            