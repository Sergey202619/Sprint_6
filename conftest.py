import pytest
from data import BASE_URL
from selenium import webdriver
from pages.base_page import BasePage

@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    browser.get(BASE_URL)
    page = BasePage(browser)
    page.accept_cookies()
    yield browser
    browser.quit()

@pytest.fixture
def scroll(driver):
    element = driver.find_element(*BasePage.BLOCK_LIST)
    driver.execute_script("arguments[0].scrollIntoView();", element)
    return True