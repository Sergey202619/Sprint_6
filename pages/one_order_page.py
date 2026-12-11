
import allure
from pages.base_page import BasePage 
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class ClientAddressOrderPage(BasePage):
    NAME_FIELD = [By.XPATH, "//input[@placeholder = '* Имя']"]
    SURNAME_FIELD = [By.XPATH, "//input[@placeholder = '* Фамилия']"]
    ADDRESS_FIELD = [By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']"]
    METRO_STATION_FIELD = [By.XPATH, "//input[@placeholder = '* Станция метро']"]
    METRO_STATION_MEANING = [By.XPATH, "//button[@value='{n}']"] # and normalize-space()='Красносельская']"]
    TELEFON_FIELD = [By.XPATH, "//input[contains(@placeholder,'Телефон')]"]
    BUTTON_NEXT = (By.XPATH, '//button[normalize-space()="Далее"]')
    LOGO_SCOOTER = (By.XPATH, "//a[@class = 'Header_LogoScooter__3lsAR']")

    @allure.step("Выбор станции метро из выпадающего списка")
    def choice_metro_station(self, n):
        by, locator = self.METRO_STATION_MEANING
        self.click_order_button((by, locator.format(n=n)))

    @allure.step("Заполнение имени, фамилии, адреса, телефона в форме заказа самоката")
    def order_name_address(self, name, surname, telephon, address, n):
        self.find_element_with_wait(self.NAME_FIELD).send_keys(name)
        self.find_element_with_wait(self.SURNAME_FIELD).send_keys(surname)
        self.find_element_with_wait(self.ADDRESS_FIELD).send_keys(address)
        self.click_order_button(self.METRO_STATION_FIELD)
        self.choice_metro_station(n)
        self.find_element_with_wait(self.TELEFON_FIELD).send_keys(telephon)
        
