import matplotlib.pyplot as plt
import pandas as pd

#read the dataset
df= pd.read_csv('netflix_titles.csv')

#clean data
df= df.dropna(subset=['type','release_year','rating','country','duration'])

#Bar graph for type- Movie and Tv Shows
type_counts= df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values, color=['skyblue', 'salmon'])
plt.title('Number of Movies and TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png', dpi=300, bbox_inches="tight")
plt.show()

#Pie chart for ratings
rating_counts= df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Percentage of Content Rating')
plt.tight_layout()
plt.savefig('content_rating_distribution.png', dpi=300, bbox_inches="tight")
plt.show()

#histogram for movie durations
movie_df= df[df['type']=='Movie'].copy()
movie_df['duration_int']=  movie_df['duration'].str.replace(' min','').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'], bins=20, color='lightgreen', edgecolor='black')
plt.title('Distribution of Movie Durations on Netflix')
plt.xlabel('Duration (minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('movie_duration_distribution.png', dpi=300, bbox_inches="tight")
plt.show()

#Scatter plot for release year vs number of shows
release_counts= df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_counts.index, release_counts.values, color='red')
plt.title('Release Year vs Number of Shows')
plt.xlabel('Release Year')
plt.ylabel('Number of Shows Released')
plt.tight_layout()
plt.savefig('release_year.png', dpi=300, bbox_inches="tight")
plt.show()

#Horizontal bar chart for top 10 countries producing content
country_counts= df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index, country_counts.values, color='purple')
plt.title('Top 10 Countries by Number of Shows')
plt.xlabel('Number of Shows')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('top_countries.png', dpi=300, bbox_inches="tight")
plt.show()

#Subplots- Movies and TV Shows
content_by_year= df.groupby(['release_year','type']).size().unstack(fill_value=0)
fig, ax= plt.subplots(figsize=(10,6))

ax.plot(content_by_year.index, content_by_year['Movie'], label='Movies', color='blue')
ax.plot(content_by_year.index, content_by_year['TV Show'], label='TV Shows', color='orange')
ax.set_title('Number of Movies and TV Shows Released Over the Years')
ax.set_xlabel('Year')
ax.set_ylabel('Number of Movies')
ax.legend()
plt.tight_layout()
plt.savefig('movies_tvshows_over_years.png', dpi=300, bbox_inches="tight")
plt.show()
