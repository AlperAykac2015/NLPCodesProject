import pandas as pd


df = pd.read_json('../Data/all_movies_reviews.json', encoding='utf-8')
print(df)

all_reviews = []

for review in df['reviews']:
    for d in review:
        all_reviews .append(d['review'])
     
import json

all_reviews = []
with open('../Data/all_movies_reviews.json', 'r', encoding='utf-8') as f:
    movies = json.load(f)
    for movie in movies:
        for review in movie['reviews']:
            all_reviews.append(review['review']) 
df_reviews = pd.DataFrame({'review': all_reviews})

df_reviews.to_json('reviews.json', orient='records', force_ascii=False)    
df_reviews = pd.read_json('movie-reviews.json', encoding='utf-8')

df_reviews.to_parquet('movie-reviews.parquet')
df_reviews = pd.read_parquet('movie-reviews.parquet')

df_reviews.to_hdf('movie-reviews.hdf5', key='reviews')
df_reviews = pd.read_hdf('movie-reviews.hdf5')















