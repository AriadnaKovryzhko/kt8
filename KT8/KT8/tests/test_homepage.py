"""
Скриншотные тесты главной страницы (Login page) SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By


@allure.feature("Главная страница")
@allure.story("Отображение страницы логина")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Полный скриншот страницы авторизации SauceDemo")
def test_login_page_full_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Сделать полный скриншот страницы"):
        allure.attach(
            driver.get_screenshot_as_png(),
            name="login_page_full",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что страница загружена"):
        assert driver.find_element(By.ID, "login-button").is_displayed()


@allure.feature("Главная страница")
@allure.story("Отображение логотипа")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот логотипа SauceDemo на странице входа")
def test_login_logo_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Найти логотип и сделать его скриншот"):
        logo = driver.find_element(By.CLASS_NAME, "login_logo")
        allure.attach(
            logo.screenshot_as_png,
            name="login_logo",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что логотип отображается"):
        assert logo.is_displayed()
        assert logo.text == "Swag Labs"


@allure.feature("Главная страница")
@allure.story("Отображение формы входа")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Скриншот формы авторизации с полями ввода")
def test_login_form_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Найти форму входа и сделать её скриншот"):
        login_form = driver.find_element(By.CLASS_NAME, "login_wrapper-inner")
        allure.attach(
            login_form.screenshot_as_png,
            name="login_form",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что поля ввода отображаются"):
        username_field = driver.find_element(By.ID, "user-name")
        password_field = driver.find_element(By.ID, "password")
        assert username_field.is_displayed()
        assert password_field.is_displayed()


@allure.feature("Главная страница")
@allure.story("Кнопка входа")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот кнопки Login")
def test_login_button_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Найти кнопку Login и сделать её скриншот"):
        login_button = driver.find_element(By.ID, "login-button")
        allure.attach(
            login_button.screenshot_as_png,
            name="login_button",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что кнопка активна"):
        assert login_button.is_enabled()
        assert login_button.get_attribute("value") == "Login"
