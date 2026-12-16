# Blog API

## Адреса

**Управление**

- http://127.0.0.1:8000/admin/ — админка
- http://127.0.0.1:8000/swagger/ — документация Swagger
- http://127.0.0.1:8000/redoc/ — документация ReDoc

**Пользователи**

- `POST /api/v1/users/registration/` — регистрация
- `POST /api/v1/users/authorization/` — получить токен

**Посты**

- `GET /api/v1/posts/` — список постов (`?page=2` — следующая страница)
- `POST /api/v1/posts/` — создать пост
- `GET /api/v1/posts/{id}/` — один пост
- `PUT /api/v1/posts/{id}/` — изменить свой пост
- `DELETE /api/v1/posts/{id}/` — удалить свой пост

**Комментарии**

- `GET /api/v1/posts/{id}/comments/` — список комментариев
- `POST /api/v1/posts/{id}/comments/` — добавить комментарий
- `PUT /api/v1/posts/{id}/comments/{comment_id}/` — изменить свой комментарий
- `DELETE /api/v1/posts/{id}/comments/{comment_id}/` — удалить свой комментарий

Все запросы, кроме `GET`, регистрации и авторизации, требуют заголовок `Authorization: Token <токен>`.
Новый пользователь неактивен: перед авторизацией его нужно активировать в админке (Users → Active).

## Как запустить

1. Создать базу в PostgreSQL и файл `.env` рядом с `manage.py` с переменными
   `SECRET`, `NAME_DB`, `USER_DB`, `PASSWORD_DB`, `HOST_DB`, `PORT_DB`.
2. Выполнить команды:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
