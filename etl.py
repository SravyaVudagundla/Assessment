import pandas as pd
import requests
from sqlalchemy import create_engine

# ---------- CONFIGURATION ----------
API_KEY = '645d5b2d'
DB_URL = 'sqlite:///movies.db'   # Or your MySQL/Postgres URL
engine = create_engine(DB_URL)

# ---------- EXTRACT ----------
movies = pd.read_csv('data/movies.csv')
ratings = pd.read_csv('data/ratings.csv')

# ---------- TRANSFORM ----------
def fetch_movie_details(title):
    url = f'http://www.omdbapi.com/?t={title}&apikey={API_KEY}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data.get("Response") == "True":
            return {
                'Director': data.get('Director'),
                'Plot': data.get('Plot'),
                'BoxOffice': data.get('BoxOffice'),
                'Year': data.get('Year')
            }
    return {'Director': None, 'Plot': None, 'BoxOffice': None, 'Year': None}

movies_extra = []
for _, row in movies.iterrows():
    details = fetch_movie_details(row['title'])
    movies_extra.append({
        'movie_id': row['movieId'],
        'title': row['title'],
        'genres': row['genres'],
        'director': details['Director'],
        'plot': details['Plot'],
        'box_office': details['BoxOffice'],
        'year': details['Year']
    })

movies_df = pd.DataFrame(movies_extra)

# ---------- LOAD ----------
movies_df.to_sql('movies', engine, if_exists='replace', index=False)
ratings.to_sql('ratings', engine, if_exists='replace', index=False)

print("Data pipeline completed successfully!")