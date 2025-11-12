"""
Movie Data Module
Generates and manages movie dataset with ratings
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Sample movie database
MOVIES_DATABASE = [
    # Action Movies
    {"title": "The Dark Knight", "genre": "Action", "year": 2008, "director": "Christopher Nolan", "rating": 9.0},
    {"title": "Inception", "genre": "Action", "year": 2010, "director": "Christopher Nolan", "rating": 8.8},
    {"title": "Mad Max: Fury Road", "genre": "Action", "year": 2015, "director": "George Miller", "rating": 8.1},
    {"title": "John Wick", "genre": "Action", "year": 2014, "director": "Chad Stahelski", "rating": 7.4},
    {"title": "The Matrix", "genre": "Action", "year": 1999, "director": "Wachowski Brothers", "rating": 8.7},
    
    # Drama Movies
    {"title": "The Shawshank Redemption", "genre": "Drama", "year": 1994, "director": "Frank Darabont", "rating": 9.3},
    {"title": "Forrest Gump", "genre": "Drama", "year": 1994, "director": "Robert Zemeckis", "rating": 8.8},
    {"title": "The Godfather", "genre": "Drama", "year": 1972, "director": "Francis Ford Coppola", "rating": 9.2},
    {"title": "Schindler's List", "genre": "Drama", "year": 1993, "director": "Steven Spielberg", "rating": 9.0},
    {"title": "Fight Club", "genre": "Drama", "year": 1999, "director": "David Fincher", "rating": 8.8},
    
    # Comedy Movies
    {"title": "The Grand Budapest Hotel", "genre": "Comedy", "year": 2014, "director": "Wes Anderson", "rating": 8.1},
    {"title": "Superbad", "genre": "Comedy", "year": 2007, "director": "Greg Mottola", "rating": 7.6},
    {"title": "The Hangover", "genre": "Comedy", "year": 2009, "director": "Todd Phillips", "rating": 7.7},
    {"title": "Groundhog Day", "genre": "Comedy", "year": 1993, "director": "Harold Ramis", "rating": 8.0},
    {"title": "Monty Python and the Holy Grail", "genre": "Comedy", "year": 1975, "director": "Terry Gilliam", "rating": 8.2},
    
    # Sci-Fi Movies
    {"title": "Interstellar", "genre": "Sci-Fi", "year": 2014, "director": "Christopher Nolan", "rating": 8.6},
    {"title": "Blade Runner 2049", "genre": "Sci-Fi", "year": 2017, "director": "Denis Villeneuve", "rating": 8.0},
    {"title": "The Terminator", "genre": "Sci-Fi", "year": 1984, "director": "James Cameron", "rating": 8.1},
    {"title": "2001: A Space Odyssey", "genre": "Sci-Fi", "year": 1968, "director": "Stanley Kubrick", "rating": 8.3},
    {"title": "Arrival", "genre": "Sci-Fi", "year": 2016, "director": "Denis Villeneuve", "rating": 7.9},
    
    # Horror Movies
    {"title": "The Shining", "genre": "Horror", "year": 1980, "director": "Stanley Kubrick", "rating": 8.4},
    {"title": "Get Out", "genre": "Horror", "year": 2017, "director": "Jordan Peele", "rating": 7.7},
    {"title": "A Quiet Place", "genre": "Horror", "year": 2018, "director": "John Krasinski", "rating": 7.5},
    {"title": "The Conjuring", "genre": "Horror", "year": 2013, "director": "James Wan", "rating": 7.5},
    {"title": "Hereditary", "genre": "Horror", "year": 2018, "director": "Ari Aster", "rating": 7.3},
    
    # Romance Movies
    {"title": "The Notebook", "genre": "Romance", "year": 2004, "director": "Nick Cassavetes", "rating": 7.8},
    {"title": "La La Land", "genre": "Romance", "year": 2016, "director": "Damien Chazelle", "rating": 8.0},
    {"title": "Eternal Sunshine of the Spotless Mind", "genre": "Romance", "year": 2004, "director": "Michel Gondry", "rating": 8.3},
    {"title": "Before Sunrise", "genre": "Romance", "year": 1995, "director": "Richard Linklater", "rating": 8.1},
    {"title": "Pride and Prejudice", "genre": "Romance", "year": 2005, "director": "Joe Wright", "rating": 7.8},
    
    # Thriller Movies
    {"title": "Se7en", "genre": "Thriller", "year": 1995, "director": "David Fincher", "rating": 8.6},
    {"title": "Gone Girl", "genre": "Thriller", "year": 2014, "director": "David Fincher", "rating": 8.1},
    {"title": "Shutter Island", "genre": "Thriller", "year": 2010, "director": "Martin Scorsese", "rating": 8.2},
    {"title": "The Silence of the Lambs", "genre": "Thriller", "year": 1991, "director": "Jonathan Demme", "rating": 8.6},
    {"title": "Prisoners", "genre": "Thriller", "year": 2013, "director": "Denis Villeneuve", "rating": 8.1},
    
    # Animation Movies
    {"title": "Spirited Away", "genre": "Animation", "year": 2001, "director": "Hayao Miyazaki", "rating": 8.6},
    {"title": "Toy Story", "genre": "Animation", "year": 1995, "director": "John Lasseter", "rating": 8.3},
    {"title": "WALL-E", "genre": "Animation", "year": 2008, "director": "Andrew Stanton", "rating": 8.4},
    {"title": "Inside Out", "genre": "Animation", "year": 2015, "director": "Pete Docter", "rating": 8.1},
    {"title": "Coco", "genre": "Animation", "year": 2017, "director": "Lee Unkrich", "rating": 8.4},
]


def generate_movie_dataset():
    """Generate movie dataset"""
    movies_df = pd.DataFrame(MOVIES_DATABASE)
    movies_df['movie_id'] = range(1, len(movies_df) + 1)
    
    # Reorder columns
    movies_df = movies_df[['movie_id', 'title', 'genre', 'year', 'director', 'rating']]
    
    return movies_df


def generate_user_ratings(num_users=100, num_ratings_per_user=15):
    """Generate synthetic user ratings"""
    movies_df = generate_movie_dataset()
    num_movies = len(movies_df)
    
    ratings_data = []
    
    for user_id in range(1, num_users + 1):
        # Each user rates random movies
        num_ratings = random.randint(num_ratings_per_user - 5, num_ratings_per_user + 5)
        movie_ids = random.sample(range(1, num_movies + 1), min(num_ratings, num_movies))
        
        for movie_id in movie_ids:
            # Get movie's actual rating
            movie_rating = movies_df[movies_df['movie_id'] == movie_id]['rating'].values[0]
            
            # Generate user rating with some variance
            user_rating = movie_rating + np.random.normal(0, 1.0)
            user_rating = max(1.0, min(10.0, user_rating))  # Clamp between 1-10
            user_rating = round(user_rating, 1)
            
            # Generate timestamp
            days_ago = random.randint(0, 365)
            timestamp = datetime.now() - timedelta(days=days_ago)
            
            ratings_data.append({
                'user_id': user_id,
                'movie_id': movie_id,
                'rating': user_rating,
                'timestamp': timestamp
            })
    
    ratings_df = pd.DataFrame(ratings_data)
    return ratings_df


def get_movie_features(movies_df):
    """Extract features from movies for content-based filtering"""
    # Create feature matrix
    features = []
    
    for _, movie in movies_df.iterrows():
        feature_dict = {
            'movie_id': movie['movie_id'],
            'title': movie['title'],
            'genre': movie['genre'],
            'director': movie['director'],
            'year_decade': (movie['year'] // 10) * 10,  # Group by decade
            'rating_category': 'high' if movie['rating'] >= 8.0 else 'medium' if movie['rating'] >= 7.0 else 'low'
        }
        features.append(feature_dict)
    
    return pd.DataFrame(features)


def create_user_movie_matrix(ratings_df):
    """Create user-movie rating matrix"""
    matrix = ratings_df.pivot_table(
        index='user_id',
        columns='movie_id',
        values='rating',
        fill_value=0
    )
    return matrix


def get_popular_movies(ratings_df, movies_df, top_n=10):
    """Get most popular movies by average rating and number of ratings"""
    movie_stats = ratings_df.groupby('movie_id').agg({
        'rating': ['mean', 'count']
    }).reset_index()
    
    movie_stats.columns = ['movie_id', 'avg_rating', 'num_ratings']
    
    # Calculate popularity score (weighted by number of ratings)
    movie_stats['popularity_score'] = (
        movie_stats['avg_rating'] * np.log1p(movie_stats['num_ratings'])
    )
    
    # Merge with movie details
    popular = movie_stats.merge(movies_df, on='movie_id')
    popular = popular.sort_values('popularity_score', ascending=False).head(top_n)
    
    return popular[['movie_id', 'title', 'genre', 'year', 'avg_rating', 'num_ratings']]


def get_movies_by_genre(movies_df, genre):
    """Get movies filtered by genre"""
    return movies_df[movies_df['genre'] == genre].sort_values('rating', ascending=False)


def get_user_profile(user_id, ratings_df, movies_df):
    """Get user's rating history and preferences"""
    user_ratings = ratings_df[ratings_df['user_id'] == user_id].merge(
        movies_df, on='movie_id'
    )
    
    if user_ratings.empty:
        return None
    
    # Calculate user preferences
    genre_preferences = user_ratings.groupby('genre')['rating'].mean().sort_values(ascending=False)
    director_preferences = user_ratings.groupby('director')['rating'].mean().sort_values(ascending=False)
    
    profile = {
        'user_id': user_id,
        'num_ratings': len(user_ratings),
        'avg_rating': user_ratings['rating'].mean(),
        'favorite_genres': genre_preferences.head(3).to_dict(),
        'favorite_directors': director_preferences.head(3).to_dict(),
        'rated_movies': user_ratings[['title', 'genre', 'rating']].to_dict('records')
    }
    
    return profile


if __name__ == "__main__":
    # Generate and display sample data
    print("="*60)
    print("MOVIE RECOMMENDATION SYSTEM - DATA MODULE")
    print("="*60)
    
    # Generate movies
    movies = generate_movie_dataset()
    print(f"\n📽️  Generated {len(movies)} movies")
    print("\nSample movies:")
    print(movies.head(10))
    
    # Generate ratings
    ratings = generate_user_ratings(num_users=50, num_ratings_per_user=10)
    print(f"\n⭐ Generated {len(ratings)} ratings from 50 users")
    print("\nSample ratings:")
    print(ratings.head(10))
    
    # Popular movies
    popular = get_popular_movies(ratings, movies, top_n=5)
    print("\n🔥 Top 5 Popular Movies:")
    print(popular)
    
    # User profile
    profile = get_user_profile(1, ratings, movies)
    if profile:
        print(f"\n👤 User 1 Profile:")
        print(f"   Total ratings: {profile['num_ratings']}")
        print(f"   Average rating: {profile['avg_rating']:.2f}")
        print(f"   Favorite genres: {list(profile['favorite_genres'].keys())}")
