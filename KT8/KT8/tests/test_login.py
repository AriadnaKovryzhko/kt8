"""
Скриншотные тесты процесса авторизации SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Авторизация")
@allure.story("Успешная авторизация")
@allure.severity(allure.severity_level.BLOCKER)
@allure.description("Полный скриншот после успешного входа в систему")
def test_successful_login_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Ввести логин и пароль"):
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

    with allure.step("Нажать кнопку Login"):
        driver.find_element(By.ID, "login-button").click()

    with allure.step("Дождаться загрузки страницы товаров"):
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
        )

    with allure.step("Сделать полный скриншот страницы товаров"):
        allure.attach(
            driver.get_screenshot_as_png(),
            name="successful_login_inventory",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что авторизация прошла успешно"):
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"


@allure.feature("Авторизация")
@allure.story("Ошибка авторизации")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот сообщения об ошибке при неверном пароле")
def test_login_error_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Ввести неверные учётные данные"):
        driver.find_element(By.ID, "user-name").send_keys("invalid_user")
        driver.find_element(By.ID, "password").send_keys("wrong_password")

    with allure.step("Нажать кнопку Login"):
        driver.find_element(By.ID, "login-button").click()

    with allure.step("Сделать скриншот сообщения об ошибке"):
        error_element = driver.find_element(By.CLASS_NAME, "error-message-container")
        allure.attach(
            error_element.screenshot_as_png,
            name="login_error_message",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что сообщение об ошибке отображается"):
        assert error_element.is_displayed()
        assert "Epic sadface" in error_element.text


@allure.feature("Авторизация")
@allure.story("Заблокированный пользователь")
@allure.severity(allure.severity_level.MINOR)
@allure.description("Скриншот ошибки для заблокированного пользователя")
def test_locked_user_error_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Ввести данные заблокированного пользователя"):
        driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

    with allure.step("Нажать кнопку Login"):
        driver.find_element(By.ID, "login-button").click()

    with allure.step("Сделать полный скриншот с ошибкой"):
        allure.attach(
            driver.get_screenshot_as_png(),
            name="locked_user_error_full",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить сообщение об ошибке"):
        error_element = driver.find_element(By.CLASS_NAME, "error-message-container")
        assert error_element.is_displayed()
        assert "locked out" in error_element.text.lower()
