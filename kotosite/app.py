import requests
import random
from datetime import date, datetime
from flask import Flask, render_template

app = Flask(__name__)

#Подключаю маршруты для каждой страницы

@app.route('/')
def index():
    return render_template('index.html')

cat_of_day_cache = {'date': None, 'cat': None}  # хранилище

@app.route('/cat_of_the_day')
def cat_of_the_day():
    today = date.today()
    
    # если кот уже загружен сегодня — берём из памяти
    if cat_of_day_cache['date'] == today:
        cat = cat_of_day_cache['cat']
    else:
        # иначе загружаем нового и сохраняем
        response = requests.get('https://api.thecatapi.com/v1/images/search?limit=1')
        cat = response.json()[0]
        cat_of_day_cache['date'] = today
        cat_of_day_cache['cat'] = cat
    
    return render_template('cat_of_the_day.html', cat=cat)    

@app.route('/facts')
def facts():
    return render_template('facts.html')

@app.route('/gallery')
def gallery():
    response = requests.get('https://api.thecatapi.com/v1/images/search?limit=50')
    cats = response.json()
    print(len(cats))  # выведет в терминал сколько котов получили
    return render_template('gallery.html', cats=cats)

@app.route('/game')
def game():
    return render_template('game.html')

@app.route('/memes')
def memes():
    return render_template('memes.html')

@app.route('/random')
def random_cat(): 
    response = requests.get('https://api.thecatapi.com/v1/images/search?limit=1')
    cat = response.json()[0]
    return render_template('random.html', cat=cat)

@app.route('/api/reddit-memes')
def api_reddit_memes():
    try:
        url = 'https://www.reddit.com/r/catmemes/hot.json?limit=12'
        headers = {'User-Agent': 'kotosite'}
        response = requests.get(url, headers=headers, timeout=5)
        data = response.json()
        
        memes = []
        for post in data['data']['children']:
            post_data = post['data']
            img_url = post_data.get('url', '')
            if img_url.endswith(('.jpg', '.png', '.gif', '.jpeg')):
                memes.append({
                    'url': img_url,
                    'title': post_data.get('title', '')
                })
        
        return {'memes': memes}
    except:
        return {'memes': []}
    
if __name__ == '__main__':    
    app.run(debug=True)

