

Проект содержит автотесты для тренировочного стенда \[The Internet](https://the-internet.herokuapp.com/).

Тесты покрывают страницы: Login, Checkboxes, Add/Remove Elements.





1\. Клонируйте репозиторий.

2\. Создайте виртуальное окружение: `python -m venv .venv`

3\. Активируйте его: 

&#x20;  - Windows: `.venv\\Scripts\\activate`

&#x20;  - Mac/Linux: `source .venv/bin/activate`

4\. Установите зависимости: `pip install -r requirements.txt`

5\. Запустите тесты: `pytest -v`





\- `conftest.py` — фикстуры (запуск/закрытие браузера).

\- `pages/` — Page Object классы для страниц.

\- `tests/` — файлы с тестами.

