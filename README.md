<div align="center">

# 🐱 КотоМир

**Сайт для любителей котов — фото, мемы, игра, факты и кот дня**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat-square&logo=flask&logoColor=white)
![TheCatAPI](https://img.shields.io/badge/TheCatAPI-integrated-FF6B6B?style=flat-square)
![Reddit](https://img.shields.io/badge/Reddit_Memes-r%2Fcatmemes-FF4500?style=flat-square&logo=reddit&logoColor=white)

</div>

---

## О проекте

**КотоМир** — небольшой Flask-сайт, посвящённый кошкам. Загружает фото из [TheCatAPI](https://thecatapi.com), подтягивает мемы с Reddit и хранит «кота дня» в памяти сервера — чтобы он не менялся при каждом обновлении страницы.

---

## Страницы

| Маршрут | Описание |
|---|---|
| `/` | Главная — навигация + пиксельные коты |
| `/gallery` | Сетка из 50 случайных котофото |
| `/random` | Один случайный кот по кнопке |
| `/cat_of_the_day` | Кот дня (кэшируется до полуночи) |
| `/memes` | Горячие мемы с r/catmemes |
| `/facts` | Интересные факты о кошках |
| `/game` | Пиксельная мини-игра |

---

## Стек

- **Python + Flask** — backend и шаблоны (Jinja2)
- **TheCatAPI** — фото котов для галереи, рандома и кота дня
- **Reddit JSON API** — мемы из r/catmemes
- **HTML / CSS** — фронтенд с пиксельными иллюстрациями

---

## Запуск

```bash
# 1. Клонировать репозиторий
git clone https://github.com/4aechek44/CatsSite.git
cd CatsSite/kotosite

# 2. Установить зависимости
pip install flask requests

# 3. Запустить
python app.py
```

Сайт откроется на `http://localhost:5000`

---


<div align="center">
  Сделано с 🐾 и Python
</div>
