from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
    BUN_INGREDIENT = (By.XPATH, "//a[contains(@href, '/ingredient/')]")
    BUN_COUNTER = (By.XPATH, "//a[contains(@href, '/ingredient/')]//p[contains(@class, 'counter_counter__num')]")
    SAUCE_INGREDIENT = (By.XPATH, "//h2[text()='Соусы']/following-sibling::ul[1]//a[contains(@href, '/ingredient/')]")
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    INGREDIENT_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")
    BASKET_DROP_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2")
    REAL_ORDER_NUMBER_IN_MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//h2[normalize-space()!='' and normalize-space()!='9999']"
    )


class FeedPageLocators:
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDER_IN_PROGRESS_BY_NUMBER = (By.XPATH, "//*[contains(text(), 'В работе')]/following-sibling::ul//li[normalize-space(.)='{}']")
