import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from data.helpers import generate_user_data
from data.urls import Url, Endpoint

@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser_name = request.param

    if browser_name == 'chrome':
        options = ChromeOptions()
        options.add_argument('--headless')
        driver = webdriver.Chrome(options=options)

    elif browser_name == 'firefox':
        options = FirefoxOptions()
        options.add_argument('--headless')
        driver = webdriver.Firefox(options=options)

    driver.maximize_window()
    driver.get(Url.BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)

@pytest.fixture
def login_user(driver):
    payload = generate_user_data()
    response = requests.post(f"{Url.BASE_URL}{Endpoint.REGISTER}", json=payload)
    data = response.json()

    access_token = data["accessToken"]
    refresh_token = data["refreshToken"]

    driver.execute_script(f"window.localStorage.setItem('accessToken', '{access_token}');")
    driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
    driver.refresh()

    yield driver

    requests.delete(
        f"{Url.BASE_URL}{Endpoint.USER}",
        headers={"Authorization": access_token}
    )
    