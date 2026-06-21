"""
Скриншотные тесты дополнительных элементов интерфейса SauceDemo.
"""
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Элементы интерфейса")
@allure.story("Боковое меню")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот открытого бокового меню (бургер-меню)")
def test_burger_menu_screenshot(login):
    with allure.step("Открыть бургер-меню"):
        WebDriverWait(login, 5).until(
            EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
        ).click()

    with allure.step("Дождаться появления меню"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "bm-menu"))
        )

    with allure.step("Сделать скриншот бокового меню"):
        menu = login.find_element(By.CLASS_NAME, "bm-menu")
        allure.attach(
            menu.screenshot_as_png,
            name="burger_menu",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить пункты меню"):
        menu_items = login.find_elements(By.CLASS_NAME, "bm-item")
        menu_texts = [item.text for item in menu_items]
        assert "All Items" in menu_texts
        assert "Logout" in menu_texts


@allure.feature("Элементы интерфейса")
@allure.story("Фильтр товаров")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("Скриншот выпадающего списка фильтра товаров")
def test_inventory_filter_screenshot(login):
    with allure.step("Дождаться загрузки страницы товаров"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container"))
        )

    with allure.step("Сделать скриншот фильтра"):
        filter_element = login.find_element(By.CLASS_NAME, "product_sort_container")
        allure.attach(
            filter_element.screenshot_as_png,
            name="inventory_filter",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что фильтр отображается"):
        assert filter_element.is_displayed()
        assert filter_element.tag_name == "select"


@allure.feature("Элементы интерфейса")
@allure.story("Футер страницы")
@allure.severity(allure.severity_level.MINOR)
@allure.description("Скриншот футера страницы товаров")
def test_footer_screenshot(login):
    with allure.step("Дождаться загрузки страницы"):
        WebDriverWait(login, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "footer"))
        )

    with allure.step("Проскроллить к футеру"):
        footer = login.find_element(By.CLASS_NAME, "footer")
        login.execute_script("arguments[0].scrollIntoView(true);", footer)

    with allure.step("Сделать скриншот футера"):
        allure.attach(
            footer.screenshot_as_png,
            name="page_footer",
            attachment_type=allure.attachment_type.PNG,
        )

    with allure.step("Проверить, что футер содержит социальные ссылки"):
        social_items = login.find_elements(By.CLASS_NAME, "social")
        assert len(social_items) > 0, "Социальные ссылки не найдены"
