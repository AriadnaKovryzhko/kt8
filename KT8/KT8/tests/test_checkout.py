"""
Скриншотные тесты процесса оформления заказа (Checkout) SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Оформление заказа")
@allure.story("Форма оформления")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Полный скриншот формы оформления заказа")
def test_checkout_step_one_screenshot(login):
    with allure.step("Добавить товар в корзину"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "btn_inventory"))
        )
        login.find_element(By.CLASS_NAME, "btn_inventory").click()

    with allure.step("Перейти в корзину и нажать Checkout"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(login, 5).until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

    with allure.step("Дождаться загрузки формы оформления"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "checkout_info_container"))
        )

    with allure.step("Сделать полный скриншот формы оформления"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="checkout_step_one",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что форма загружена"):
        assert login.find_element(By.ID, "first-name").is_displayed()
        assert login.find_element(By.ID, "last-name").is_displayed()
        assert login.find_element(By.ID, "postal-code").is_displayed()


@allure.feature("Оформление заказа")
@allure.story("Подтверждение заказа")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Полный скриншот страницы подтверждения заказа (Checkout Overview)")
def test_checkout_overview_screenshot(login):
    with allure.step("Добавить товар в корзину"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "btn_inventory"))
        )
        login.find_element(By.CLASS_NAME, "btn_inventory").click()

    with allure.step("Перейти к оформлению заказа"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(login, 5).until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

    with allure.step("Заполнить форму и продолжить"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "first-name"))
        )
        login.find_element(By.ID, "first-name").send_keys("Test")
        login.find_element(By.ID, "last-name").send_keys("User")
        login.find_element(By.ID, "postal-code").send_keys("12345")
        login.find_element(By.ID, "continue").click()

    with allure.step("Дождаться загрузки страницы подтверждения"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "checkout_summary_container"))
        )

    with allure.step("Сделать полный скриншот подтверждения заказа"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="checkout_overview",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что страница подтверждения загружена"):
        summary_info = login.find_element(By.CLASS_NAME, "summary_info")
        assert summary_info.is_displayed()
        assert login.find_element(By.ID, "finish").is_displayed()


@allure.feature("Оформление заказа")
@allure.story("Завершение заказа")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот страницы успешного завершения заказа")
def test_checkout_complete_screenshot(login):
    with allure.step("Добавить товар в корзину"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "btn_inventory"))
        )
        login.find_element(By.CLASS_NAME, "btn_inventory").click()

    with allure.step("Пройти оформление заказа"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(login, 5).until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "first-name"))
        )
        login.find_element(By.ID, "first-name").send_keys("Test")
        login.find_element(By.ID, "last-name").send_keys("User")
        login.find_element(By.ID, "postal-code").send_keys("12345")
        login.find_element(By.ID, "continue").click()

    with allure.step("Нажать Finish для завершения заказа"):
        WebDriverWait(login, 5).until(
            EC.element_to_be_clickable((By.ID, "finish"))
        ).click()

    with allure.step("Дождаться страницы завершения"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "checkout_complete_container"))
        )

    with allure.step("Сделать полный скриншот страницы завершения"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="checkout_complete",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что заказ завершён"):
        complete_header = login.find_element(By.CLASS_NAME, "complete-header")
        assert complete_header.is_displayed()
        assert "THANK YOU" in complete_header.text.upper()
