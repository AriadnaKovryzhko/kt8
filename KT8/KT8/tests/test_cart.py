"""
Скриншотные тесты корзины SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Корзина")
@allure.story("Пустая корзина")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Полный скриншот пустой корзины")
def test_empty_cart_screenshot(login):
    with allure.step("Перейти в корзину"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    with allure.step("Дождаться загрузки страницы корзины"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "cart_contents_container"))
        )

    with allure.step("Сделать полный скриншот пустой корзины"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="empty_cart_full",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что корзина пуста"):
        cart_list = login.find_element(By.CLASS_NAME, "cart_list")
        cart_items = cart_list.find_elements(By.CLASS_NAME, "cart_item")
        assert len(cart_items) == 0, "Корзина не пуста!"


@allure.feature("Корзина")
@allure.story("Корзина с товарами")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Полный скриншот корзины с добавленным товаром")
def test_cart_with_item_screenshot(login):
    with allure.step("Добавить первый товар в корзину"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
        )
        add_button = login.find_element(By.CLASS_NAME, "btn_inventory")
        add_button.click()

    with allure.step("Перейти в корзину"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    with allure.step("Дождаться загрузки корзины"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.ID, "cart_contents_container"))
        )

    with allure.step("Сделать полный скриншот корзины с товаром"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="cart_with_item_full",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что товар отображается в корзине"):
        cart_items = login.find_elements(By.CLASS_NAME, "cart_item")
        assert len(cart_items) > 0, "В корзине нет товаров!"


@allure.feature("Корзина")
@allure.story("Элемент корзины")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот отдельного элемента корзины с товаром")
def test_cart_item_element_screenshot(login):
    with allure.step("Добавить первый товар в корзину"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
        )
        login.find_element(By.CLASS_NAME, "btn_inventory").click()

    with allure.step("Перейти в корзину"):
        login.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    with allure.step("Дождаться загрузки корзины"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "cart_item"))
        )

    with allure.step("Сделать скриншот элемента корзины"):
        cart_item = login.find_element(By.CLASS_NAME, "cart_item")
        allure.attach(
            cart_item.screenshot_as_png,
            name="cart_item_element",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что элемент содержит название и цену"):
        item_name = cart_item.find_element(By.CLASS_NAME, "inventory_item_name")
        item_price = cart_item.find_element(By.CLASS_NAME, "inventory_item_price")
        assert item_name.is_displayed()
        assert item_price.is_displayed()
