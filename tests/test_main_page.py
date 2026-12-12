import allure
from data.urls import Url, Endpoint

@allure.epic('Учебный сервис Stellar Burgers')
@allure.feature('Главная страница')
@allure.story('Основная функциональность')
class TestMainPage:
    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_opens_constructor(self, main_page):
        main_page.click_order_feed_button()
        main_page.click_constructor_button()

        with allure.step('Проверяем переход'):
            assert main_page.get_current_url() == f'{Url.BASE_URL}/'

    @allure.title('Переход по клику на «Лента Заказов»')
    def test_click_order_feed_opens_order_feed(self, main_page):
        main_page.click_order_feed_button()

        with allure.step('Проверяем переход'):
            assert main_page.get_current_url() == f'{Url.BASE_URL}{Endpoint.FEED}'

    @allure.title('Клик на ингредиент открывает модальное окно с деталями ингредиента')    
    def test_click_ingredient_modal_window_opened(self, main_page):
        main_page.click_ingredient()

        with allure.step('Проверяем, что окно открылось'):
            assert main_page.is_ingredient_details_visible()

    @allure.title('Клик по крестику закрывает модальное окно с деталями ингредиента')    
    def test_click_close_modal_window_closed(self, main_page):
        main_page.click_ingredient()
        main_page.close_modal()

        with allure.step('Проверяем, что окно закрылось'):
            assert main_page.is_ingredient_details_closed()

    @allure.title('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается')
    def test_add_ingredient_increases_counter(self, main_page):
        counter_before = main_page.get_ingredient_counter()
        main_page.add_ingredient_to_basket()
        counter_after = main_page.get_ingredient_counter()

        with allure.step('Проверяем увеличение счётчика ингредиента'):
            assert counter_after > counter_before
