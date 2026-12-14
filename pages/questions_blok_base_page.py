
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class QuestionBlockPage(BasePage):

    DROPDOWN_QUESTION_0 = [By.XPATH, "//div[@id = 'accordion__heading-0']"]
    DROPDOWN_QUESTION_1 = [By.XPATH, "//div[@id = 'accordion__heading-1']"]
    DROPDOWN_QUESTION_2 = [By.XPATH, "//div[@id = 'accordion__heading-2']"]
    DROPDOWN_QUESTION_3 = [By.XPATH, "//div[@id = 'accordion__heading-3']"]
    DROPDOWN_QUESTION_4 = [By.XPATH, "//div[@id = 'accordion__heading-4']"]
    DROPDOWN_QUESTION_5 = [By.XPATH, "//div[@id = 'accordion__heading-5']"]
    DROPDOWN_QUESTION_6 = [By.XPATH, "//div[@id = 'accordion__heading-6']"]
    DROPDOWN_QUESTION_7 = [By.XPATH, "//div[@id = 'accordion__heading-7']"]
    DROPDOWN_ANSWER_0 = [By.XPATH, "//div[@id = 'accordion__panel-0']//p"]
    DROPDOWN_ANSWER_1 = [By.XPATH, "//div[@id = 'accordion__panel-1']//p"]
    DROPDOWN_ANSWER_2 = [By.XPATH, "//div[@id = 'accordion__panel-2']//p"]
    DROPDOWN_ANSWER_3 = [By.XPATH, "//div[@id = 'accordion__panel-3']//p"]
    DROPDOWN_ANSWER_4 = [By.XPATH, "//div[@id = 'accordion__panel-4']//p"]
    DROPDOWN_ANSWER_5 = [By.XPATH, "//div[@id = 'accordion__panel-5']//p"]
    DROPDOWN_ANSWER_6 = [By.XPATH, "//div[@id = 'accordion__panel-6']//p"]
    DROPDOWN_ANSWER_7 = [By.XPATH, "//div[@id = 'accordion__panel-7']//p"]

