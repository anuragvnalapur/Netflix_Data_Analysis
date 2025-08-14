import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

netflix_data = pd.read_csv('netflix.csv')
netflix_data

1. (a)
1. Un-nesting the columns a. Un-nest the columns those have cells with multiple commaseparated values by creating multiple rows
def unnest_column(df,col):
    df = df.dropna(subset=[col]).copy()
    df[col] = df[col].str.split(', ')
    return df.explode(col).reset_index(drop=True)

columns_to_unnest = ['director','cast','country','listed_in']


for col in columns_to_unnest:
    netflix_data = unnest_column(netflix_data, col)
netflix_data.head()


netflix_data.shape

2. (a)
2. Handling null values a. For categorical variables with null values, update those rows asunknown_column_name. 

def fill_missing_values(df, columns):
    for col in columns:
        unknown_placeholder =f"Unknown{col.capitalize()}"
        df[col].fillna(unknown_placeholder, inplace=True)
    return df


categorical_columns = ['director', 'cast', 'country', 'rating'] 
unnested_netflix_data_fixed = netflix_data.copy()
for col in columns_to_unnest:
    unnested_netflix_data_fixed = unnest_column(unnested_netflix_data_fixed, col)

unnested_netflix_data_fixed = fill_missing_values(unnested_netflix_data_fixed, categorical_columns)
unnested_netflix_data_fixed.isnull().sum(), unnested_netflix_data_fixed.head()

def fill_missing_numerical(df, columns): 
    for col in columns:
        df[col].fillna(0, inplace=True) 
    return df
numerical_columns = netflix_data.select_dtypes(include=['float64', 'int64']).columns 
netflix_data = fill_missing_numerical(netflix_data, numerical_columns)
netflix_data.isnull().sum() 
netflix_data.head()


1.	Find the counts of each categorical variable both using graphical and non- graphical analysis.
a.	For Non-graphical Analysis:

categorical_columns = ['type', 'director', 'cast', 'country', 'rating', 'listed_in'] 
for col in categorical_columns:
    print(f"\nValue counts for column: {col}") 
    print(netflix_data[col].value_counts())
    
    
2.	Comparison of tv shows vs. movies.
a.	Find the number of movies produced in each country and pick the top 10 countries.

movies_data = netflix_data[netflix_data['type'] == 'Movie']

movies_per_country = movies_data.groupby('country')['title'].nunique().reset_index()

top_10_countries_movies = movies_per_country.sort_values(by='title', ascending=False).head() 
top_10_countries_movies.columns = ['Country', 'Number of Movies']
print(top_10_countries_movies)

plt.figure(figsize=(10, 6))
plt.barh(top_10_countries_movies['Country'], 
top_10_countries_movies['Number of Movies'], 
plt.gca().invert_yaxis()
plt.title('Top 10 Countries by Number of Movies Produced') 
plt.xlabel('Number of Movies')
plt.ylabel('Country') 
plt.show()


b. Find the number of Tv-Shows produced in each country and pick the top 10 countries.

tv_shows_data = netflix_data[netflix_data['type'] == 'TV Show']

tv_shows_per_country = tv_shows_data.groupby('country')['title'].nunique().reset_index() 
top_10_countries_tv_shows = tv_shows_per_country.sort_values(by='title', ascending=False) 
top_10_countries_tv_shows.columns = ['Country', 'Number of TV Shows']
print(top_10_countries_tv_shows)

plt.figure(figsize=(10, 6))
 
plt.barh(top_10_countries_tv_shows['Country'], 
top_10_countries_tv_shows['Number of TV Sh plt.gca().
invert_yaxis()
plt.title('Top 10 Countries by Number of TV Shows Produced') 
plt.xlabel('Number of TV Shows')
plt.ylabel('Country') 
plt.show()



3.	What is the best time to launch a TV show?
a.	Find which is the best week to release the Tv-show or the movie. Do the analysis separately for Tv-shows and Movies

netflix_data['date_added'] = pd.to_datetime(netflix_data['date_added'], errors='coerce') 
netflix_data['week'] = netflix_data['date_added'].dt.isocalendar().week()
movies_data = netflix_data[netflix_data['type'] == 'Movie']
movies_per_week = movies_data.groupby('week')['title'].count().reset_index() 
movies_per_week.columns = ['Week', 'Number of Movies']

tv_shows_data = netflix_data[netflix_data['type'] == 'TV Show']
tv_shows_per_week = tv_shows_data.groupby('week')['title'].count().reset_index() 
tv_shows_per_week.columns = ['Week', 'Number of TV Shows']

plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
plt.plot(movies_per_week['Week'], movies_per_week['Number of Movies'], marker='o', color= plt.title('Number of Movies Released Each Week')
plt.xlabel('Week Number')
plt.ylabel('Number of Movies') 
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(tv_shows_per_week['Week'], tv_shows_per_week['Number of TV Shows'], marker='o', color= plt.title('Number of TV Shows Released Each Week')
plt.title('Number of TV Shows Released Each Week')
plt.xlabel('Week Number')
plt.ylabel('Number of TV Shows') plt.grid(True)

plt.tight_layout() 
plt.show()


best_week_movies = movies_per_week.loc[movies_per_week['Number of Movies'].idxmax()]
best_week_tv_shows = tv_shows_per_week.loc[tv_shows_per_week['Number of TV Shows'].idxmax()]

best_week_movies
best_week_tv_shows

b.	Find which is the best month to release the Tv-show or the movie. Do the analysis separately for Tv-shows and Movies

netflix_data['date_added'] = pd.to_datetime(netflix_data['date_added'], errors='coerce') 
netflix_data['month'] = netflix_data['date_added'].dt.month
movies_data = netflix_data[netflix_data['type'] == 'Movie']
movies_per_month = movies_data.groupby('month')['title'].count().reset_index() 
movies_per_month.columns = ['Month', 'Number of Movies']

tv_shows_data = netflix_data[netflix_data['type'] == 'TV Show']
tv_shows_per_month = tv_shows_data.groupby('month')['title'].count().reset_index() 
tv_shows_per_month.columns = ['Month', 'Number of TV Shows']

plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
plt.bar(movies_per_month['Month'], movies_per_month['Number of Movies'], color='lightblue plt.title('Number of Movies Released Each Month')
plt.xlabel('Month')
plt.ylabel('Number of Movies') plt.xticks(range(1, 13))
plt.grid(axis='y')
plt.subplot(1, 2, 2)
plt.bar(tv_shows_per_month['Month'], tv_shows_per_month['Number of TV Shows'], color='lig plt.title('Number of TV Shows Released Each Month')
plt.xlabel('Month')
plt.ylabel('Number of TV Shows') plt.xticks(range(1, 13))
plt.grid(axis='y')
plt.tight_layout() 
plt.show()

best_month_movies = movies_per_month.loc[movies_per_month['Number of Movies'].idxmax()]
best_month_tv_shows = tv_shows_per_month.loc[tv_shows_per_month['Number of TV Shows'].idxmax()]

best_month_movies
best_month_tv_shows

4.	Analysis of actors/directors of different types of shows/movies.
a.	Identify the top 10 directors who have appeared in most movies or TV shows.

directors_data = netflix_data.dropna(subset=['director'])

top_directors = directors_data.groupby('director')['title'].nunique().reset_index() 
top_directors.columns = ['Director', 'Number of Titles']
top_10_directors = top_directors.sort_values(by='Number of Titles', ascending=False).head() 
plt.figure(figsize=(12, 6))
sns.barplot(x='Number of Titles', y='Director', data=top_10_directors, palette='viridis')
plt.title('Top 10 Directors with Most TV Shows/Movies') 
plt.xlabel('Number of Titles Directed')
plt.ylabel('Director')
plt.grid(axis='x', linestyle='--') 
plt.show()

print(top_10_directors)


b.	Identify the top 10 directors who have appeared in most movies or TV shows.

netflix_data['director'] = netflix_data['director'].fillna('')
netflix_data['director'] = netflix_data['director'].apply(lambda x: x.split(', ')) 
directors_exploded = netflix_data.explode('director')
directors_count = directors_exploded.groupby('director')['title'].nunique().reset_index() 
directors_count.columns = ['Director', 'Number of Titles']

directors_count = directors_count[directors_count['Director'] != '']
top_10_directors = directors_count.sort_values(by='Number of Titles', ascending=False).head() 
plt.figure(figsize=(12, 6))
sns.barplot(x='Number of Titles', y='Director', data=top_10_directors, palette='viridis') 
plt.title('Top 10 Directors with Most Unique TV Shows/Movies')
plt.xlabel('Number of Titles Directed') 
plt.ylabel('Director')
plt.grid(axis='x', linestyle='--') 
plt.show()

print(top_10_directors)

5.	Which genre movies are more popular or produced more

from wordcloud import WordCloud 
import matplotlib.pyplot as plt

netflix_data['listed_in'] = netflix_data['listed_in'].fillna('')
 
all_genres = ' '.join(netflix_data['listed_in'])

all_genres = all_genres.replace(', ', ' ').replace(' ', ' ')
wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='viridis' 
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear') 
plt.axis('off')
plt.title('Word Cloud of Most Produced Genres on Netflix', fontsize=16) 
plt.show()


6.	Find after how many days the movie will be added to Netflix after the release of the movie

netflix_data['date_added'] = pd.to_datetime(netflix_data['date_added'], errors='coerce') 
netflix_data['release_year'] = pd.to_datetime(netflix_data['release_year'], format='%Y','%m','%d')

netflix_data = netflix_data.dropna(subset=['date_added', 'release_year'])
netflix_data['days_to_add'] = (netflix_data['date_added'] - netflix_data['release_year']) 
mode_days_to_add = netflix_data['days_to_add'].mode()[0]







