"""
Скриншотные тесты страницы товаров (Inventory) SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Страница товаров")
@allure.story("Отображение списка товаров")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description("Полный скриншот страницы со списком товаров")
def test_inventory_full_screenshot(login):
    with allure.step("Дождаться загрузки списка товаров"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
        )

    with allure.step("Сделать полный скриншот страницы товаров"):
        allure.attach(
            login.get_screenshot_as_png(),
            name="inventory_page_full",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что товары отображаются"):
        inventory_items = login.find_elements(By.CLASS_NAME, "inventory_item")
        assert len(inventory_items) > 0, "Список товаров пуст!"


@allure.feature("Страница товаров")
@allure.story("Карточка товара")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот отдельной карточки товара")
def test_inventory_item_card_screenshot(login):
    with allure.step("Дождаться загрузки карточек товаров"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
        )

    with allure.step("Найти первую карточку товара и сделать её скриншот"):
        first_item = login.find_element(By.CLASS_NAME, "inventory_item")
        allure.attach(
            first_item.screenshot_as_png,
            name="inventory_item_card",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что карточка содержит название и цену"):
        name = first_item.find_element(By.CLASS_NAME, "inventory_item_name")
        price = first_item.find_element(By.CLASS_NAME, "inventory_item_price")
        assert name.is_displayed()
        assert price.is_displayed()


@allure.feature("Страница товаров")
@allure.story("Шапка страницы")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот шапки страницы товаров")
def test_inventory_header_screenshot(login):
    with allure.step("Дождаться загрузки страницы"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "header_container"))
        )

    with allure.step("Найти шапку и сделать её скриншот"):
        header = login.find_element(By.CLASS_NAME, "header_container")
        allure.attach(
            header.screenshot_as_png,
            name="inventory_header",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что шапка содержит логотип и корзину"):
        app_logo = login.find_element(By.CLASS_NAME, "app_logo")
        cart_icon = login.find_element(By.CLASS_NAME, "shopping_cart_link")
        assert app_logo.is_displayed()
        assert cart_icon.is_displayed()


@allure.feature("Страница товаров")
@allure.story("Изображение товара")
@allure.severity(allure.severity_level.MINOR)
@allure.description("Скриншот изображения первого товара в списке")
def test_inventory_item_image_screenshot(login):
    with allure.step("Дождаться загрузки карточек товаров"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
        )

    with allure.step("Найти изображение первого товара и сделать скриншот"):
        first_item = login.find_element(By.CLASS_NAME, "inventory_item")
        img = first_item.find_element(By.CSS_SELECTOR, "img.inventory_item_img")
        allure.attach(
            img.screenshot_as_png,
            name="inventory_item_image",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что изображение отображается"):
        assert img.is_displayed()
