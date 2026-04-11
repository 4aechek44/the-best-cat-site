<div align="center">

# 🐱 CatsSite

**A cat website — photos, memes, a game, facts, and a cat of the day**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat-square&logo=flask&logoColor=white)
![TheCatAPI](https://img.shields.io/badge/TheCatAPI-integrated-FF6B6B?style=flat-square)
![Reddit](https://img.shields.io/badge/Reddit_Memes-r%2Fcatmemes-FF4500?style=flat-square&logo=reddit&logoColor=white)

</div>

---

## About

**KotoMir** is a small Flask website dedicated to cats. It fetches photos from [TheCatAPI](https://thecatapi.com), pulls memes from Reddit, and caches the "cat of the day" in server memory so it doesn't change on every page refresh.

---

## Pages

| Route | Description |
|---|---|
| `/` | Home — navigation + pixel cats |
| `/gallery` | Grid of 50 random cat photos |
| `/random` | One random cat on button click |
| `/cat_of_the_day` | Cat of the day (cached until midnight) |
| `/memes` | Hot memes from r/catmemes |
| `/facts` | Interesting facts about cats |
| `/game` | Pixel mini-game |

---

## Stack

- **Python + Flask** — backend and templates (Jinja2)
- **TheCatAPI** — cat photos for gallery, random and cat of the day
- **Reddit JSON API** — memes from r/catmemes
- **HTML / CSS** — frontend with pixel art illustrations

---

## Getting Started

```bash
git clone https://github.com/4aechek44/CatsSite.git
cd CatsSite/kotosite

pip install flask requests

python app.py
```

Open `http://localhost:5000`

---

<div align="center">
  Made with 🐾 and Python
</div>
