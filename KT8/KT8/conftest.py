"""
Фикстуры и хуки для скриншотного тестирования с интеграцией Allure.
"""
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service


@pytest.fixture(scope="function")
def driver():
    """Фикстура WebDriver с настройками окна."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    # Selenium 4.11+ использует встроенный Selenium Manager для управления драйверами
    # chromedriver должен быть в PATH или будет найден автоматически
    try:
        # Пробуем использовать Selenium Manager (встроен в Selenium 4.11+)
        driver = webdriver.Chrome(options=options)
    except Exception:
        # Fallback: если chromedriver уже установлен вручную в папке drivers/
        from selenium.webdriver.chrome.service import Service as ChromeService
        import os
        driver_path = os.path.join(os.path.dirname(__file__), "drivers", "chromedriver.exe")
        if os.path.exists(driver_path):
            service = ChromeService(executable_path=driver_path)
            driver = webdriver.Chrome(service=service, options=options)
        else:
            raise

    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.fixture(scope="function")
def login(driver):
    """Фикстура для авторизации на SauceDemo."""
    driver.get("https://www.saucedemo.com/")
    from selenium.webdriver.common.by import By
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    return driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Хук, автоматически прикрепляющий скриншот к Allure-отчёту
    при падении теста (Failed).
    """
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="failure_screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass  # игнорируем ошибки скриншота при падении