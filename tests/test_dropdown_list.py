

import allure
from pages.questions_blok_base_page import QuestionBlockPage 

class TestDropdownList:

    @allure.title("Проверка выпадающего ответа на 1 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_0(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
         
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_0)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_0).is_displayed()

    @allure.title("Проверка выпадающего ответа на 2 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_1(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_1)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_1).is_displayed()

    @allure.title("Проверка выпадающего ответа на 3 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_2(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_2)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_2).is_displayed()

    @allure.title("Проверка выпадающего ответа на 4 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_3(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_3)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_3).is_displayed()        

    @allure.title("Проверка выпадающего ответа на 5 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_4(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_4)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_4).is_displayed() 

    @allure.title("Проверка выпадающего ответа на 6 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_5(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_5)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_5).is_displayed()   

    @allure.title("Проверка выпадающего ответа на 7 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_6(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_6)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_6).is_displayed()  

    @allure.title("Проверка выпадающего ответа на 8 вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_7(self, driver, scroll):
        block_question = QuestionBlockPage(driver)
        block_question.click_order_button(QuestionBlockPage.DROPDOWN_QUESTION_7)

        assert block_question.find_element_with_wait(QuestionBlockPage.DROPDOWN_ANSWER_7).is_displayed()  

        