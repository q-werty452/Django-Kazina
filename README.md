# Казына — сайт ресторана кыргызской кухни

Сайт ресторана **«Казына»**: меню по категориям, блюда недели, залы, галерея, контакты и отдельное
QR-меню для столиков. Тёмно-зелёный этнический дизайн с золотом. Всё содержимое правится из админки.

![Главная](docs/screenshots/home.jpg)

## Что умеет

- **Меню** — категории и блюда с фото, ценой и бейджами («ТОП ВКУС», «НОВИНКА», «НА ОГНЕ»…).
- **Блюда недели** — отдельная лента, отмечаются галочкой в админке.
- **Залы / атмосфера** — при наведении на зал меняется фон секции.
- **Баннер-слайдер** и **галерея** в две бегущие строки.
- **QR-меню** `/qr-menu/` — лёгкая мобильная страница для гостей за столиком. QR в подвале сам ведёт на адрес сайта.
- **Настройки сайта** одной записью: телефон, WhatsApp, адрес, часы, соцсети, карта, фото.
- **Админка** на django-unfold в фирменных цветах.
- Пустой сайт не выглядит пустым: пока в админке ничего нет, показываются демо-блоки.

| Меню | Залы |
|---|---|
| ![Меню](docs/screenshots/menu.jpg) | ![Залы](docs/screenshots/atmosphere.jpg) |

| О ресторане | Вход в админку |
|---|---|
| ![О нас](docs/screenshots/about.jpg) | ![Админка](docs/screenshots/admin-login.jpg) |

| Телефон | QR-меню |
|---|---|
| <img src="docs/screenshots/mobile.jpg" width="260"> | <img src="docs/screenshots/qr-menu.jpg" width="260"> |

## Стек

- Python 3.12+, **Django 6**
- **django-unfold** — тема админки
- Pillow, SQLite
- HTML/CSS/JS без фреймворков

## Запуск

```bash
git clone https://github.com/q-werty452/Django-Kazina.git
cd Django-Kazina

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Сайт: http://127.0.0.1:8000
- QR-меню: http://127.0.0.1:8000/qr-menu/
- Админка: http://127.0.0.1:8000/admin

## Как наполнить

1. **Настройки сайта** — контакты, фото первого экрана и блока «Философия», карта (только `src` из кода встраивания Google Maps).
2. **Категории меню** → внутри категории добавить **блюда**. Галочка «Блюдо недели» выводит его в отдельную ленту, «Активно» скрывает без удаления.
3. **Залы / Атмосфера**, **Слайды баннера**, **Галерея** (верхняя или нижняя строка).

## Структура

```
core/                 настройки, адреса
restaurant/           модели, админка, страницы, тесты
templates/index.html  главная
templates/qr_menu.html  мобильное меню для столиков
templates/admin/login.html  свой экран входа
static/css/main.css
docs/screenshots/
```

## Тесты

```bash
python manage.py test restaurant
```

## На сервер

Переменные окружения (пример в `.env.example`): `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`,
`DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`. Статику собрать `python manage.py collectstatic`
(в `staticfiles/`), дальше gunicorn + nginx.
