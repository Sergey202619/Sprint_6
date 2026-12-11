
import allure
from pages.one_order_page import ClientAddressOrderPage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class RentalPeriodOrderPage(ClientAddressOrderPage):

    DATE_FIELD = [By.XPATH, "//input[contains(@placeholder,'* Когда привезти самокат')]"]
    RENT_FIELD = [By.XPATH, "//div[normalize-space()='* Срок аренды']"]
    CHOICE_OF_TERM = [By.XPATH, "//div[contains(text(), '{value}')]"]
    CHECKBOX_COLOUR_SCOOTER = [By.XPATH, '//input[@id= "{colour}"]']
    COMMENT_FIELD = [By.XPATH, "//input[@placeholder = 'Комментарий для курьера'] "]
    ORDER_BUTTON = [By.XPATH, "//button[(contains(@class, 'Button_Middle__1CSJM') and normalize-space()='Заказать') ]"]
    BUTTON_YES = [By.XPATH, "//button[(contains(@class, 'Button_Middle__1CSJM') and normalize-space()='Да') ]"]
    WINDOW_SUCCESFUL_ORDER = [By.XPATH, "//div[@class = 'Order_ModalHeader__3FDaJ']"]  

    @allure.step("Выборо срока аренды из выпадающего списка")
    def choice_of_term(self, value):
        by, locator = self.CHOICE_OF_TERM
        self.click_order_button((by, locator.format(value=value)))

    @allure.step("Выборо цвета самоката кликом на один из двух чекбоксов")
    def choice_colour_scooter(self, colour):
        by, locator = self.CHECKBOX_COLOUR_SCOOTER
        self.click_order_button((by, locator.format(colour=colour)))

    @allure.step("Заполнение даты и срока аренды в форме заказа самоката")
    def  order_date_rental_period(self, date, value, colour, comment):
        self.find_element_with_wait(self.DATE_FIELD).send_keys(date, Keys.ENTER)
        self.click_order_button(self.RENT_FIELD)
        self.choice_of_term(value)
        self.choice_colour_scooter(colour)
        self.find_element_with_wait(self.COMMENT_FIELD).send_keys(comment)



