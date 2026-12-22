# Django Catalog

Учебный сайт-каталог на Django: каталог товаров, блог, контакты и работа
с данными в PostgreSQL.

## Краткое описание

**Django Catalog** — учебный веб-проект, который демонстрирует базовую структуру
приложения на Django: маршрутизацию, контроллеры, шаблоны, модели, миграции,
административную панель, работу с медиафайлами и загрузку тестовых данных.

На сайте есть главная страница со списком товаров, страницы подробной информации
о товаре, добавления, редактирования и удаления товара, контактная информация
и раздел блога с полным CRUD.
Товары, категории и записи блога хранятся в PostgreSQL и доступны для управления
через административную панель.

## Что реализовано

- Django-проект `catalog_project`, приложения `catalog` и `blog`;
- модели `Category` и `Product`, связанные через `ForeignKey`;
- модель `BlogPost` с заголовком, содержимым, превью, датой, признаком публикации
  и счётчиком просмотров;
- миграции для моделей каталога и блога;
- подключение PostgreSQL через переменные окружения;
- медиафайлы для изображений товаров и превью блога (`MEDIA_URL`, `MEDIA_ROOT`);
- настройка административной панели: списки, фильтры и поиск;
- фикстуры с категориями, продуктами и записями блога;
- кастомная команда `load_test_data` для очистки и загрузки тестовых данных;
- главная страница со списком товаров из базы данных (`Product.objects.all()`);
- страница товара `/products/<int:pk>/` с названием, описанием, ценой и изображением;
- форма добавления товара с обязательными полями, валидацией и сохранением в базу;
- полный CRUD товаров на CBV: создание, просмотр, редактирование и удаление
  с подтверждением;
- проверка названия и описания товара на запрещённые слова без учёта регистра;
- проверка цены: отрицательное значение отклоняется с понятным сообщением;
- все поля форм стилизуются через `__init__` (`form-control`, `form-select`,
  `form-check-input` для чекбоксов);
- все контроллеры приложения `catalog` переведены на классовые представления (CBV);
- приложение `blog` с полным CRUD на CBV: список, просмотр, создание,
  редактирование и удаление записей;
- в блоге показываются только опубликованные записи, при открытии статьи
  увеличивается счётчик просмотров, после редактирования происходит переход
  на страницу изменённой записи;
- HTML-шаблоны с наследованием от `base.html` и оформлением Bootstrap 5;
- общее меню и карточки вынесены в переиспользуемые include-шаблоны;
- тесты страниц, моделей, форм, CRUD каталога и блога и команды загрузки данных.

## Стек

- Python 3.12+
- Django 6.0
- PostgreSQL (проверено на PostgreSQL 18)
- psycopg2-binary
- Pillow
- python-dotenv
- Bootstrap 5 (CDN)

## Структура проекта

```text
django-catalog/
├── blog/
│   ├── fixtures/
│   │   └── blog_posts.json          # фикстура записей блога
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── templates/blog/
│   │   ├── blogpost_list.html
│   │   ├── blogpost_detail.html
│   │   ├── blogpost_form.html
│   │   └── blogpost_confirm_delete.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py                    # модель BlogPost
│   ├── tests.py
│   ├── urls.py
│   └── views.py                     # CRUD на CBV
├── catalog/
│   ├── fixtures/
│   │   ├── categories.json          # фикстура категорий
│   │   └── products.json            # фикстура продуктов
│   ├── management/commands/
│   │   └── load_test_data.py        # загрузка тестовых данных
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── templates/catalog/
│   │   ├── includes/
│   │   │   ├── menu.html            # общее меню сайта
│   │   │   └── product_card.html    # карточка товара
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── contacts.html
│   │   ├── product_detail.html
│   │   ├── product_form.html
│   │   └── product_confirm_delete.html
│   ├── admin.py                     # настройки админки
│   ├── forms.py                     # форма товара и запрещённые слова
│   ├── models.py                    # модели Category и Product
│   ├── tests.py
│   ├── urls.py
│   └── views.py                     # контроллеры на CBV
├── catalog_project/
│   ├── settings.py
│   └── urls.py                      # include для catalog и blog
├── screenshots/                     # скриншоты shell и страниц сайта
├── static/css/style.css
├── .env.example                     # шаблон переменных окружения
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## Модели

| Модель      | Поля                                                                 |
| ----------- | -------------------------------------------------------------------- |
| `Category`  | `name`, `description`                                                |
| `Product`   | `name`, `description`, `image`, `category`, `price`, `created_at`, `updated_at` |
| `BlogPost`  | `title`, `content`, `preview`, `created_at`, `is_published`, `views_count` |

`Product.category` — внешний ключ на `Category`. При удалении категории её
продукты также удаляются (`on_delete=models.CASCADE`).

## Требования

- Python 3.12 или новее;
- pip;
- Git;
- PostgreSQL (локальный сервер или удалённая база).

## Настройка окружения

1. Клонируйте репозиторий и перейдите в его директорию:

   ```bash
   git clone https://github.com/Basrik-alt/django-catalog.git
   cd django-catalog
   ```

2. Создайте и активируйте виртуальное окружение:

   **Windows (PowerShell):**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Linux / macOS:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Создайте базу данных PostgreSQL, например через `psql`:

   ```bash
   psql -U postgres -c "CREATE DATABASE django_catalog WITH ENCODING 'UTF8';"
   ```

   То же самое можно сделать в pgAdmin: правой кнопкой по **Databases** →
   **Create** → **Database…**, имя базы — `django_catalog`.

5. Создайте файл `.env` на основе шаблона:

   **Windows:**

   ```powershell
   Copy-Item .env.example .env
   ```

   **Linux / macOS:**

   ```bash
   cp .env.example .env
   ```

   Откройте `.env` и укажите пароль пользователя PostgreSQL в `DB_PASSWORD`.
   Файл `.env` добавлен в `.gitignore` и не попадает в репозиторий.

6. Примените миграции:

   ```bash
   python manage.py migrate
   ```

7. Создайте суперпользователя для входа в админку:

   ```bash
   python manage.py createsuperuser
   ```

8. Загрузите тестовые данные одним из способов:

   ```bash
   python manage.py load_test_data
   ```

   или напрямую через фикстуры:

   ```bash
   python manage.py loaddata categories.json products.json
   ```

9. Запустите сервер разработки:

   ```bash
   python manage.py runserver
   ```

## Адреса

- главная страница со списком товаров — <http://127.0.0.1:8000/>
- страница товара — <http://127.0.0.1:8000/products/1/>
- добавление товара — <http://127.0.0.1:8000/products/add/>
- редактирование товара — <http://127.0.0.1:8000/products/1/update/>
- удаление товара — <http://127.0.0.1:8000/products/1/delete/>
- блог — <http://127.0.0.1:8000/blogs/>
- запись блога — <http://127.0.0.1:8000/blogs/1/>
- создание записи — <http://127.0.0.1:8000/blogs/create/>
- контакты — <http://127.0.0.1:8000/contacts/>
- административная панель — <http://127.0.0.1:8000/admin/>

## Страницы и форма

- **Главная** получает товары через `Product.objects.all()` и выводит их циклом
  `{% for %}`. Карточки одинаковой высоты, описание обрезается до 100 символов.
- **Страница товара** открывается по адресу `/products/<int:pk>/`, имя маршрута —
  `product_detail`. Контроллер получает объект через `get_object_or_404` и передаёт
  его в шаблон. На странице есть название, описание, цена, категория, изображение
  и кнопки редактирования и удаления.
- **Создание и редактирование товара** построены на одной форме `ProductForm`
  (`ModelForm`). Поля «Название», «Описание», «Категория» и «Цена» обязательны.
  Название должно содержать не менее 3 символов, цена не может быть отрицательной,
  а название и описание проверяются на запрещённые слова: казино, криптовалюта,
  крипта, биржа, дешево, бесплатно, обман, полиция, радар. Проверка выполняется
  без учёта регистра. При ошибках форма возвращается с сообщениями, при успехе
  товар сохраняется и открывается его страница.
- **Удаление товара** требует подтверждения на отдельной странице; после удаления
  пользователь возвращается в каталог и видит уведомление.
- Стили Bootstrap назначаются всем полям в `ProductForm.__init__`: текстовые поля
  и файлы получают `form-control`, списки — `form-select`, чекбоксы —
  `form-check-input`. Так же стилизуется форма блога.
- Общие части вынесены в `catalog/includes/menu.html` и
  `catalog/includes/product_card.html`; все страницы наследуют `base.html`.

## Блог

Приложение `blog` подключено в `INSTALLED_APPS`, а его маршруты — через
`include("blog.urls")` по префиксу `blogs/`. Все адреса заканчиваются на `/`.

| Адрес                     | Имя маршрута   | Назначение                                  |
| ------------------------- | -------------- | ------------------------------------------- |
| `/blogs/`                 | `blog:list`    | список только опубликованных записей        |
| `/blogs/create/`          | `blog:create`  | создание записи                             |
| `/blogs/<int:pk>/`        | `blog:detail`  | просмотр записи и увеличение счётчика       |
| `/blogs/<int:pk>/update/` | `blog:update`  | редактирование записи                       |
| `/blogs/<int:pk>/delete/` | `blog:delete`  | удаление записи                             |

Все контроллеры блога реализованы на CBV:

- `BlogPostListView` переопределяет `get_queryset()` и возвращает только
  записи с `is_published=True`;
- `BlogPostDetailView` переопределяет `get_object()`: при каждом открытии
  увеличивает `views_count` через `F("views_count") + 1`;
- `BlogPostCreateView` и `BlogPostUpdateView` используют общую форму
  `BlogPostForm`; после сохранения перенаправляют на страницу записи;
- `BlogPostDeleteView` удаляет запись и возвращает к списку.

Шаблоны блога наследуют общий `catalog/base.html`, поэтому используют
подшаблон с главным меню `catalog/includes/menu.html`.

## Переменные окружения

| Переменная            | Назначение                              | Пример                       |
| --------------------- | --------------------------------------- | ---------------------------- |
| `DJANGO_SECRET_KEY`   | секретный ключ Django                   | `change-me`                  |
| `DJANGO_DEBUG`        | режим отладки                           | `True`                       |
| `DJANGO_ALLOWED_HOSTS`| разрешённые хосты через запятую         | `127.0.0.1,localhost`        |
| `DB_ENGINE`           | backend базы данных                     | `django.db.backends.postgresql` |
| `DB_NAME`             | имя базы данных                         | `django_catalog`             |
| `DB_USER`             | пользователь PostgreSQL                 | `postgres`                   |
| `DB_PASSWORD`         | пароль пользователя PostgreSQL          | `your_password`              |
| `DB_HOST`             | хост базы данных                        | `127.0.0.1`                  |
| `DB_PORT`             | порт базы данных                        | `5432`                       |

## Административная панель

- **Категории:** в списке отображаются `id` и `name`, доступен поиск по названию.
- **Продукты:** в списке отображаются `id`, `name`, `price` и `category`,
  доступны фильтр по категории и поиск по `name` и `description`.
- **Записи блога:** в списке отображаются `id`, `title`, `is_published`,
  `views_count` и `created_at`; доступны фильтры и поиск по заголовку и тексту.

## Работа в Django shell

```bash
python manage.py shell
```

Примеры запросов:

```python
from catalog.models import Category, Product

Category.objects.all()
Product.objects.all()
electronics = Category.objects.get(name="Электроника")
Product.objects.filter(category=electronics)

product = Product.objects.get(name="Ноутбук Aurora 14")
product.price = 74990
product.save()
product.delete()
```

Скриншоты выполнения запросов находятся в папке `screenshots/`:

![Создание категорий и продуктов](screenshots/shell_create.png)

![Запросы, обновление и удаление](screenshots/shell_queries.png)

## Скриншоты страниц

![Главная страница со списком товаров](screenshots/home_page.png)

![Страница товара](screenshots/product_detail.png)

![Форма добавления товара](screenshots/product_form.png)

![Форма редактирования товара](screenshots/product_edit.png)

![Подтверждение удаления товара](screenshots/product_delete.png)

![Список записей блога](screenshots/blog_list.png)

![Страница записи блога](screenshots/blog_detail.png)

![Форма создания записи блога](screenshots/blog_form.png)

## Фикстуры и тестовые данные

- `catalog/fixtures/categories.json` — три категории;
- `catalog/fixtures/products.json` — шесть продуктов;
- `blog/fixtures/blog_posts.json` — три записи блога (две опубликованы, одна черновик);
- `python manage.py load_test_data` — удаляет текущие продукты, категории и записи
  блога, затем загружает все три фикстуры. Связи между продуктами и категориями
  восстанавливаются по первичным ключам.

## Тесты

```bash
python manage.py test
```

Для создания тестовой базы данных пользователь PostgreSQL должен иметь право
`CREATEDB` (у пользователя `postgres` оно есть по умолчанию).

Сейчас в проекте **38 тестов**: страницы каталога, CRUD товаров и блога,
валидация формы (запрещённые слова и отрицательная цена), стилизация полей,
счётчик просмотров, фильтрация публикаций и загрузка фикстур.

## Git workflow

В проекте используется модель GitFlow:

- `main` — стабильная версия проекта;
- `develop` — ветка для интеграции изменений;
- `feature/homework-3` — ветка с выполнением текущего домашнего задания;
- изменения попадают в `develop` через pull request.
