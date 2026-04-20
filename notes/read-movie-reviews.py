import json
import pandas as pd


with open('../Data/all_movies_reviews.json', 'r', encoding='utf-8') as f:
    movies = json.load(f)
    # for movie in movies:
    #     print(movie)
    df = pd.read_json('../Data/all_movies_reviews.json', encoding='utf-8')
    all_reviews = []

    for review in df['reviews']:
        for d in review:
            all_reviews.append(d['review'])
    print(all_reviews)
