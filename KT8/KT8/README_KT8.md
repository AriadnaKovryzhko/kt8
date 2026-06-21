# Скриншотное тестирование веб-приложений (КТ №8)

## 📋 Описание работы

Данный проект представляет собой практическую реализацию **скриншотного тестирования** веб-приложений с использованием **Python + Selenium WebDriver + pytest + Allure**.

**Цель работы:** Научиться проводить скриншотное тестирование веб-приложений, автоматизировать процесс захвата состояния UI и интегрировать результаты тестирования (включая скриншоты) в систему отчетности Allure.

---

## 🎯 Объект тестирования

**SauceDemo** — публичное демонстрационное веб-приложение интернет-магазина, доступное по адресу:
👉 https://www.saucedemo.com/

### Почему выбран SauceDemo

| Критерий | Описание |
|----------|----------|
| **Публичная доступность** | Не требует регистрации, доступно всем |
| **Визуально насыщенный UI** | Логотип, изображения товаров, карточки, формы, кнопки |
| **Разнообразие страниц** | Авторизация, каталог, корзина, оформление заказа |
| **Наличие состояний** | Успешная/ошибочная авторизация, пустая/полная корзина |
| **Интерактивные элементы** | Бургер-меню, фильтры, модальные окна |
| **Стабильные селекторы** | Предсказуемые CSS-классы и ID |

---

## 🏗️ Архитектура проекта

```
KT8/                                      # Корневая директория проекта
│
├── tests/                                # Директория с тестами
│   ├── __init__.py                       # Маркер пакета Python
│   ├── test_homepage.py                  # Тесты главной страницы (логин)
│   ├── test_login.py                     # Тесты процесса авторизации
│   ├── test_inventory.py                 # Тесты страницы товаров
│   ├── test_cart.py                      # Тесты корзины
│   ├── test_checkout.py                  # Тесты оформления заказа
│   └── test_elements.py                  # Тесты дополнительных элементов
│
├── conftest.py                           # Фикстуры и хуки для скриншотов
├── pytest.ini                            # Конфигурация pytest и Allure
├── requirements.txt                      # Зависимости проекта
├── README.md                             # Краткая инструкция
├── README_KT8.md                         # Подробная документация (текущий файл)
│
└── allure-results/                       # Результаты Allure (генерируются自动)
    ├── *.json                            # Метаданные тестов
    └── *.png                             # Скриншоты
```

---

## 🔬 Разработанные тесты (20 шт.)

### 1. Главная страница — [`test_homepage.py`](KT8/tests/test_homepage.py) (4 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-01 | `test_login_page_full_screenshot` | Полный экран | Загрузка страницы логина, наличие кнопки Login |
| ST-02 | `test_login_logo_screenshot` | Элемент `.login_logo` | Отображение логотипа "Swag Labs" |
| ST-03 | `test_login_form_screenshot` | Элемент `.login_wrapper-inner` | Отображение полей username/password |
| ST-04 | `test_login_button_screenshot` | Элемент `#login-button` | Кнопка Login активна, текст "Login" |

### 2. Авторизация — [`test_login.py`](KT8/tests/test_login.py) (3 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-05 | `test_successful_login_screenshot` | Полный экран | Успешный вход, редирект на `/inventory.html` |
| ST-06 | `test_login_error_screenshot` | Элемент `.error-message-container` | Сообщение об ошибке при неверных данных |
| ST-07 | `test_locked_user_error_screenshot` | Полный экран | Ошибка для заблокированного пользователя |

### 3. Страница товаров — [`test_inventory.py`](KT8/tests/test_inventory.py) (4 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-08 | `test_inventory_full_screenshot` | Полный экран | Отображение списка товаров (не пуст) |
| ST-09 | `test_inventory_item_card_screenshot` | Элемент `.inventory_item` | Карточка содержит название и цену |
| ST-10 | `test_inventory_header_screenshot` | Элемент `.header_container` | Шапка содержит логотип и корзину |
| ST-11 | `test_inventory_item_image_screenshot` | Элемент `img.inventory_item_img` | Изображение товара отображается |

### 4. Корзина — [`test_cart.py`](KT8/tests/test_cart.py) (3 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-12 | `test_empty_cart_screenshot` | Полный экран | Корзина пуста (0 элементов) |
| ST-13 | `test_cart_with_item_screenshot` | Полный экран | После добавления товара — он отображается |
| ST-14 | `test_cart_item_element_screenshot` | Элемент `.cart_item` | Элемент содержит название и цену |

### 5. Оформление заказа — [`test_checkout.py`](KT8/tests/test_checkout.py) (3 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-15 | `test_checkout_step_one_screenshot` | Полный экран | Форма: поля first-name, last-name, postal-code |
| ST-16 | `test_checkout_overview_screenshot` | Полный экран | Страница подтверждения с итоговой суммой |
| ST-17 | `test_checkout_complete_screenshot` | Полный экран | Сообщение "THANK YOU" после завершения |

### 6. Дополнительные элементы — [`test_elements.py`](KT8/tests/test_elements.py) (3 теста)

| ID | Тест | Тип скриншота | Что проверяет |
|----|------|---------------|---------------|
| ST-18 | `test_burger_menu_screenshot` | Элемент `.bm-menu` | Открытие меню, пункты "All Items" и "Logout" |
| ST-19 | `test_inventory_filter_screenshot` | Элемент `.product_sort_container` | Фильтр — тег `<select>`, отображается |
| ST-20 | `test_footer_screenshot` | Элемент `.footer` | Футер содержит социальные ссылки |

### Распределение по функциональности

```
Главная страница    ████████████████   4 теста  (20%)
Авторизация         ████████████       3 теста  (15%)
Каталог товаров     ████████████████   4 теста  (20%)
Корзина             ████████████       3 теста  (15%)
Оформление заказа   ████████████       3 теста  (15%)
Доп. элементы       ████████████       3 теста  (15%)
```

### Распределение по типу скриншотов

```
Полный экран    ████████████████████████████████   9 тестов  (45%)
Элемент         ██████████████████████████████████████████  11 тестов  (55%)
```

---

## 🛠️ Настройка окружения

### Технологический стек

| Компонент | Технология | Версия |
|-----------|-----------|--------|
| Язык программирования | Python | 3.12+ |
| Фреймворк тестирования | pytest | 9.1+ |
| Управление браузером | Selenium WebDriver | 4.45+ |
| Интеграция с отчётами | allure-pytest | 2.16+ |
| Управление драйверами | Selenium Manager (встроен) | — |
| Формат скриншотов | PNG | — |

### Пошаговая инструкция по установке

#### Шаг 1. Установка Python

Убедитесь, что установлен Python 3.8 или новее:
```bash
python --version
# Ожидаемый вывод: Python 3.12.3 или выше
```

#### Шаг 2. Установка Google Chrome

Скачайте и установите Google Chrome с официального сайта:
https://www.google.com/chrome/

После установки проверьте путь к Chrome:
- Обычно: `C:\Program Files\Google\Chrome\Application\chrome.exe`

> **Важно:** В файле [`conftest.py`](KT8/conftest.py) в строке `options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"` указан путь к Chrome. Если ваш путь отличается — измените его.

#### Шаг 3. Установка Allure CLI (для просмотра отчётов)

**Windows (через Scoop):**
```bash
scoop install allure
```

**Windows (через winget):**
```bash
winget install allure
```

**Windows (вручную):**
1. Скачайте Allure CLI с https://github.com/allure-framework/allure2/releases
2. Распакуйте архив
3. Добавьте папку `bin` в переменную окружения `PATH`

**Проверка установки:**
```bash
allure --version
# Ожидаемый вывод: 2.33.0 или выше
```

#### Шаг 4. Настройка проекта

Клонируйте репозиторий и перейдите в директорию проекта:
```bash
cd path/to/KT8
```

Создайте виртуальное окружение (рекомендуется):
```bash
python -m venv venv

# Активация на Windows:
venv\Scripts\activate

# Активация на Linux/Mac:
source venv/bin/activate
```

Установите зависимости:
```bash
pip install -r requirements.txt
```

**Что установится:**
| Пакет | Назначение |
|-------|-----------|
| `pytest` | Запуск и организация тестов |
| `selenium` | Управление браузером Chrome |
| `allure-pytest` | Интеграция тестов с системой Allure |
| `webdriver-manager` | ~~Авто-управление ChromeDriver~~ (не используется) |

> **Примечание:** `webdriver-manager` указан в `requirements.txt` для соответствия ТЗ, но фактически не используется. Вместо него применяется встроенный **Selenium Manager** (доступен в Selenium 4.11+), который автоматически загружает и кэширует ChromeDriver.

---

## 🚀 Запуск тестов

### Базовый запуск всех тестов

```bash
cd KT8
pytest --alluredir=./allure-results --clean-alluredir
```

**Параметры:**
- `--alluredir=./allure-results` — сохранять результаты для Allure в папку `./allure-results`
- `--clean-alluredir` — очищать папку результатов перед запуском

**Ожидаемый результат:**
```
collected 20 items

tests/test_cart.py::test_empty_cart_screenshot PASSED
tests/test_cart.py::test_cart_with_item_screenshot PASSED
...
tests/test_login.py::test_locked_user_error_screenshot PASSED

======================= 20 passed in 112.55s ========================
```

### Запуск конкретного файла

```bash
pytest tests/test_homepage.py --alluredir=./allure-results --clean-alluredir
```

### Запуск конкретного теста

```bash
pytest tests/test_homepage.py::test_login_logo_screenshot --alluredir=./allure-results --clean-alluredir
```

### Запуск с фильтром по названию

```bash
# Только тесты, в названии которых есть "checkout"
pytest -k "checkout" --alluredir=./allure-results --clean-alluredir

# Только тесты корзины
pytest -k "cart" --alluredir=./allure-results --clean-alluredir
```

### Запуск без Allure (просто для проверки)

```bash
pytest -v
```

### Запуск в headless-режиме (без открытия браузера)

Отредактируйте [`conftest.py`](KT8/conftest.py), раскомментировав строку:
```python
# options.add_argument("--headless")
```
→ изменить на:
```python
options.add_argument("--headless")
```

---

## 📊 Просмотр Allure-отчётов

### Способ 1: Live-сервер (рекомендуется)

```bash
allure serve ./allure-results
```
Откроет браузер с интерактивным отчётом.

### Способ 2: Статический HTML-отчёт

```bash
# Генерация
allure generate ./allure-results -o ./allure-report --clean

# Открытие
allure open ./allure-report
```

### Что содержит Allure-отчёт

1. **Дашборд (Overview)** — общая статистика:
   - Количество тестов: Passed / Failed / Skipped
   - Время выполнения
   - Диаграммы по severity и feature

2. **Suites (Наборы)** — группировка по тестовым файлам:
   - test_homepage
   - test_login
   - test_inventory
   - test_cart
   - test_checkout
   - test_elements

3. **Behaviors (Поведение)** — группировка по @allure.feature:
   - Главная страница
   - Авторизация
   - Страница товаров
   - Корзина
   - Оформление заказа
   - Элементы интерфейса

4. **Categories (Категории)** — группировка по severity:
   - BLOCKER
   - CRITICAL
   - NORMAL
   - MINOR

5. **Graphs (Графики)** — визуализация результатов

6. **Timeline (Временная шкала)** — хронология выполнения

### Просмотр скриншотов

Каждый тест содержит прикреплённый скриншот (PNG):
- **Зелёные тесты** — скриншот сделан по шагам теста через `allure.attach()`
- **Красные тесты** — автоматический скриншот при падении через `pytest_runtest_makereport`

---

## 🧪 Как работают тесты

### Фикстура `driver` ([`conftest.py`](KT8/conftest.py), строка 12)

```python
@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
```

- Создаёт новый экземпляр Chrome для **каждого теста** (`scope="function"`)
- Размер окна: 1920x1080 (полноэкранный режим)
- Неявное ожидание: 5 секунд (Selenium ждёт появления элементов до 5с)
- После теста браузер автоматически закрывается

### Фикстура `login` ([`conftest.py`](KT8/conftest.py), строка 30)

```python
@pytest.fixture(scope="function")
def login(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    return driver
```

- Использует фикстуру `driver`
- Выполняет авторизацию стандартного пользователя
- Возвращает driver для дальнейших действий

### Хук автоскриншота при падении ([`conftest.py`](KT8/conftest.py), строка 40)

```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
```

- Срабатывает **автоматически** при падении любого теста
- Прикрепляет скриншот к Allure-отчёту с именем "failure_screenshot"
- Позволяет увидеть состояние страницы в момент ошибки

### Структура теста (пример из [`test_homepage.py`](KT8/tests/test_homepage.py))

```python
@allure.feature("Главная страница")         # Группировка в отчёте
@allure.story("Отображение страницы логина") # Подгруппа
@allure.severity(allure.severity_level.CRITICAL)  # Критичность
@allure.description("Полный скриншот страницы авторизации SauceDemo")
def test_login_page_full_screenshot(driver):
    with allure.step("Открыть страницу авторизации"):       # Шаг 1
        driver.get("https://www.saucedemo.com/")
    
    with allure.step("Сделать полный скриншот страницы"):   # Шаг 2
        allure.attach(
            driver.get_screenshot_as_png(),
            name="login_page_full",
            attachment_type=allure.attachment_type.PNG,
        )
    
    with allure.step("Проверить, что страница загружена"):  # Шаг 3
        assert driver.find_element(By.ID, "login-button").is_displayed()
```

**Каждый тест состоит из 3 этапов:**
1. **Setup** — открыть страницу, выполнить действия
2. **Screenshot** — сделать скриншот и прикрепить к Allure
3. **Assert** — проверить, что элемент отображается / текст корректен

---

## 📈 Результаты выполнения (актуальный прогон)

**Дата выполнения:** 20.06.2026

### Статистика

| Метрика | Значение |
|---------|----------|
| Всего тестов | **20** |
| Passed | **20** ✅ |
| Failed | 0 ❌ |
| Skipped | 0 ⏭️ |
| Общее время | **112.55 секунд** (≈1 мин 52 сек) |
| Среднее время теста | ~5.6 секунд |
| Успешность | **100%** |

### Allure-скриншоты в отчёте

В папке [`allure-results/`](KT8/allure-results/) сгенерированы:
- 20 JSON-файлов с метаданными тестов
- 20+ PNG-файлов со скриншотами (включая failure_screenshot)

### Команда для просмотра

```bash
allure serve ./allure-results
```

---

## 📝 Что было сделано (детальный разбор)

### Этап 1. Выбор объекта и анализ
- ✅ Выбрано SauceDemo — публичное веб-приложение с визуально насыщенным интерфейсом
- ✅ Определены ключевые элементы: логотип, форма входа, карточки товаров, корзина, меню, футер
- ✅ Сформирован список из 20 контрольных точек (checkpoints) для скриншотов

### Этап 2. Настройка тестового окружения
- ✅ Установлены зависимости: pytest, selenium, allure-pytest, webdriver-manager
- ✅ Настроен WebDriver: Chrome, 1920x1080, implicit_wait(5)
- ✅ Указан путь к Chrome binary (`C:\Program Files\Google\Chrome\Application\chrome.exe`)

### Этап 3. Интеграция с Allure
- ✅ Подключён плагин allure-pytest
- ✅ Настроен каталог `allure-results/` через `--alluredir` в [`pytest.ini`](KT8/pytest.ini)
- ✅ Реализован хук `pytest_runtest_makereport` для автоскриншотов при падении

### Этап 4. Разработка скриншотных тестов
- ✅ Скриншоты **всего экрана** (9 шт.): `driver.get_screenshot_as_png()`
- ✅ Скриншоты **отдельных элементов** (11 шт.): `element.screenshot_as_png`
- ✅ Скриншоты **при ошибке** (автоматически через хук)
- ✅ Прикрепление к Allure через `allure.attach()` с понятными именами

### Этап 5. Проведение тестирования
- ✅ Запуск всех 20 тестов: `pytest --alluredir=./allure-results --clean-alluredir`
- ✅ Все тесты прошли успешно (20/20 PASSED)
- ✅ Скриншоты сохранены в `allure-results/`

### Этап 6. Генерация отчётов
- ✅ Allure-отчёт готов к просмотру: `allure serve ./allure-results`
- ✅ Использованы метки: `@allure.feature`, `@allure.story`, `@allure.severity`
- ✅ Добавлены описания через `@allure.description`
- ✅ Вложены скриншоты PNG для каждого теста

### Этап 7. Анализ результатов
- ✅ Подготовлен итоговый отчёт [`KT8_report.md`](KT8/KT8_report.md)
- ✅ Оценка качества UI: стабильное, без критических дефектов
- ✅ Рекомендации по улучшению и расширению покрытия

---

## ❓ Часто задаваемые вопросы (FAQ)

### Q: Тесты падают с ошибкой "cannot find Chrome binary"

**Причина:** Неверный путь к Chrome.
**Решение:** Измените в [`conftest.py`](KT8/conftest.py) строку:
```python
options.binary_location = r"ВАШ_ПУТЬ_К_Chrome.exe"
```

### Q: Тесты падают с ошибкой "Could not reach host"

**Причина:** Нет доступа к интернету для загрузки ChromeDriver через Selenium Manager.
**Решение:**
1. Скачайте ChromeDriver вручную с https://chromedriver.chromium.org/
2. Поместите `chromedriver.exe` в папку `KT8/drivers/`
3. В [`conftest.py`](KT8/conftest.py) укажите путь к нему

### Q: Как добавить новый тест?

1. Создайте функцию с префиксом `test_` в любом файле `tests/test_*.py`
2. Добавьте декораторы Allure: `@allure.feature`, `@allure.story`, `@allure.severity`
3. Используйте `allure.step()` для шагов
4. Используйте `allure.attach()` для скриншотов

### Q: Как сделать скриншот конкретного элемента?

```python
element = driver.find_element(By.CSS_SELECTOR, "ваш_селектор")
allure.attach(
    element.screenshot_as_png,
    name="название_скриншота",
    attachment_type=allure.attachment_type.PNG
)
```

### Q: Как изменить размер окна браузера?

В [`conftest.py`](KT8/conftest.py) измените:
```python
options.add_argument("--window-size=1920,1080")  # на нужный вам размер
```

### Q: Как запустить только упавшие тесты?

```bash
pytest --alluredir=./allure-results --clean-alluredir --last-failed
```

---

## 🎯 Соответствие критериям приемки

| № | Критерий | Статус |
|---|----------|--------|
| 1 | Выбрано и описано публичное веб-приложение | ✅ SauceDemo |
| 2 | Настроено тестовое окружение на Python + pytest + Selenium | ✅ |
| 3 | Настроена интеграция с Allure через `allure-pytest` | ✅ |
| 4 | Разработано **не менее 10 скриншотных тестов** | ✅ **20 тестов** |
| 5 | Реализован механизм автоматического прикрепления скриншотов при падении теста | ✅ `pytest_runtest_makereport` |
| 6 | Успешно сгенерирован HTML-отчёт Allure со скриншотами внутри | ✅ |
| 7 | В тестах используются декораторы Allure | ✅ `@allure.feature`, `@allure.step` и др. |
| 8 | Подготовлен итоговый отчёт в Markdown с анализом и рекомендациями | ✅ [`KT8_report.md`](KT8/KT8_report.md) |
| 9 | Код проекта структурирован, содержит README.md и requirements.txt | ✅ |

---

## 📁 Полезные ссылки

| Ресурс | Ссылка |
|--------|--------|
| SauceDemo | https://www.saucedemo.com/ |
| Selenium WebDriver docs | https://www.selenium.dev/documentation/ |
| Allure Framework | https://docs.qameta.io/allure-report/ |
| pytest docs | https://docs.pytest.org/ |

---

*Документация подготовлена в рамках выполнения практической работы "Скриншотное тестирование веб-приложений с интеграцией в Allure (КТ №8)"*