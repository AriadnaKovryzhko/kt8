# Скриншотное тестирование веб-приложений с интеграцией в Allure

## Описание проекта

Проект предназначен для скриншотного тестирования веб-приложения **SauceDemo** (`https://www.saucedemo.com/`) с использованием **Selenium WebDriver**, **pytest** и интеграцией с системой отчетности **Allure**.

### Объект тестирования

**SauceDemo** — демонстрационное веб-приложение для интернет-магазина, предоставляющее:
- Страницу авторизации с формой входа
- Каталог товаров с карточками и изображениями
- Корзину покупок
- Процесс оформления заказа
- Адаптивную вёрстку и интерактивные элементы (бургер-меню, фильтры)

## Структура проекта

```
KT8/
├── tests/
│   ├── __init__.py
│   ├── test_homepage.py      # Скриншоты главной страницы (логин)
│   ├── test_login.py          # Скриншоты процесса авторизации
│   ├── test_inventory.py      # Скриншоты страницы товаров
│   ├── test_cart.py           # Скриншоты корзины
│   ├── test_checkout.py       # Скриншоты оформления заказа
│   └── test_elements.py       # Скриншоты доп. элементов (меню, фильтр, футер)
├── conftest.py                # Фикстуры WebDriver и хук для скриншотов при падении
├── pytest.ini                 # Конфигурация pytest и Allure
├── requirements.txt           # Зависимости проекта
└── README.md                  # Инструкция по запуску
```

## Требования

- Python 3.8+
- Google Chrome (последняя версия)
- Allure CLI (для генерации отчётов)

## Установка

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd KT8
```

### 2. Создание и активация виртуального окружения

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

### Запуск всех тестов с генерацией Allure-результатов

```bash
pytest --alluredir=./allure-results --clean-alluredir
```

### Запуск конкретного тестового файла

```bash
pytest tests/test_homepage.py --alluredir=./allure-results --clean-alluredir
```

### Запуск с фильтром по метке

```bash
pytest -k "checkout" --alluredir=./allure-results --clean-alluredir
```

## Генерация и просмотр Allure-отчёта

### Открыть отчёт в браузере (live-сервер)

```bash
allure serve ./allure-results
```

### Сгенерировать статический HTML-отчёт

```bash
allure generate ./allure-results -o ./allure-report --clean
```

### Открыть статический отчёт

```bash
allure open ./allure-report
```

## Описание тестов

| # | Файл | Тест | Тип скриншота | Описание |
|---|------|------|---------------|----------|
| 1 | `test_homepage.py` | `test_login_page_full_screenshot` | Полный экран | Проверка загрузки страницы логина |
| 2 | `test_homepage.py` | `test_login_logo_screenshot` | Элемент | Скриншот логотипа Swag Labs |
| 3 | `test_homepage.py` | `test_login_form_screenshot` | Элемент | Скриншот формы входа |
| 4 | `test_homepage.py` | `test_login_button_screenshot` | Элемент | Скриншот кнопки Login |
| 5 | `test_login.py` | `test_successful_login_screenshot` | Полный экран | После успешной авторизации |
| 6 | `test_login.py` | `test_login_error_screenshot` | Элемент | Сообщение об ошибке входа |
| 7 | `test_login.py` | `test_locked_user_error_screenshot` | Полный экран | Ошибка заблокированного пользователя |
| 8 | `test_inventory.py` | `test_inventory_full_screenshot` | Полный экран | Страница каталога товаров |
| 9 | `test_inventory.py` | `test_inventory_item_card_screenshot` | Элемент | Карточка первого товара |
| 10 | `test_inventory.py` | `test_inventory_header_screenshot` | Элемент | Шапка страницы товаров |
| 11 | `test_inventory.py` | `test_inventory_item_image_screenshot` | Элемент | Изображение товара |
| 12 | `test_cart.py` | `test_empty_cart_screenshot` | Полный экран | Пустая корзина |
| 13 | `test_cart.py` | `test_cart_with_item_screenshot` | Полный экран | Корзина с товаром |
| 14 | `test_cart.py` | `test_cart_item_element_screenshot` | Элемент | Элемент товара в корзине |
| 15 | `test_checkout.py` | `test_checkout_step_one_screenshot` | Полный экран | Форма оформления заказа |
| 16 | `test_checkout.py` | `test_checkout_overview_screenshot` | Полный экран | Подтверждение заказа |
| 17 | `test_checkout.py` | `test_checkout_complete_screenshot` | Полный экран | Завершение заказа |
| 18 | `test_elements.py` | `test_burger_menu_screenshot` | Элемент | Боковое меню |
| 19 | `test_elements.py` | `test_inventory_filter_screenshot` | Элемент | Фильтр сортировки товаров |
| 20 | `test_elements.py` | `test_footer_screenshot` | Элемент | Футер страницы |

## Автоматические скриншоты при падении

В файле `conftest.py` реализован хук `pytest_runtest_makereport`, который автоматически прикрепляет скриншот страницы к Allure-отчёту в случае падения любого теста.

## Allure-декораторы

В тестах используются следующие декораторы Allure:
- `@allure.feature` — для группировки по функциональности
- `@allure.story` — для подгрупп внутри feature
- `@allure.severity` — для указания критичности (BLOCKER, CRITICAL, NORMAL, MINOR)
- `@allure.description` — для описания теста
- `allure.step()` — для логирования шагов внутри теста
- `allure.attach()` — для прикрепления скриншотов к отчёту