# Selenium WebDriver UI-тестування

## Інструкція запуску

### Локальний запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

### Паралельний запуск

```bash
pytest -n auto
```

### Запуск з видимим браузером

```bash
SELENIUM_HEADLESS=false pytest
```

### Allure-звіт

```bash
pytest
allure serve allure-results
```

Якщо `allure` не встановлено (потрібен Node.js):

```bash
pytest
npx allure serve allure-results
```
