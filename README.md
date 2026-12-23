# Foodgram — «Продуктовый помощник»

**Foodgram** — это онлайн-сервис и API, на котором пользователи могут публиковать рецепты, подписываться на публикации других авторов, добавлять понравившиеся рецепты в «Избранное» и скачивать сводный список покупок для выбранных блюд.

---

## Стек технологий

* **Backend:** Python 3.11, Django, Django REST Framework, Djoser, Gunicorn
* **Frontend:** React (SPA)
* **База данных:** PostgreSQL 15
* **Веб-сервер / прокси:** Nginx
* **Инфраструктура и CI/CD:** Docker, Docker Compose, GitHub Actions

---

## Структура проекта

```text
foodgram/
├── .github/workflows/       # Пайплайн CI/CD (build, push, deploy)
├── backend/                 # Django-приложение (API, модели, миграции, статика)
├── frontend/                # React SPA и Dockerfile сборки статики
└── infra/                   # docker-compose.production.yml и nginx.conf
```

---

## Полезные ссылки

* **Фронтенд:** `http://89.169.137.117/`
* **Админ-панель Django:** `http://89.169.137.117/admin/`

---

## Автор

Проект разработан @marySHpy.