# selenium-pytest corpus

Selenium + pytest suite (page-object pattern).

## Layout
- `conftest.py` — `driver`, `base_url`, `api_base_url`, `credentials` fixtures
- `pages/` — page objects (LoginPage, InventoryPage)
- `utils/helpers.py` — waits
- `tests/` — `test_*.py`, `*_test.py`, plus plain `smoke.py`

## Run
```
pip install -r requirements.txt
BASE_URL=https://www.saucedemo.com pytest
```
