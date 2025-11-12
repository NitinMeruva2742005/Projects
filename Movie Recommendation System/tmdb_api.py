"""
TMDB API Integration
Fetches real movie data from The Movie Database API
"""

import requests
import pandas as pd
from datetime import datetime
import json
import os

# TMDB API Configuration
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

# You need to get your own API key from https://www.themoviedb.org/settings/api
# For demo purposes, using environment variable
TMDB_API_KEY = os.environ.get('TMDB_API_KEY', 'e4b3075974a0854362bad0333045e2ec')


class TMDBClient:
    """Client for TMDB API"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or TMDB_API_KEY
        self.base_url = TMDB_BASE_URL
        self.image_base_url = TMDB_IMAGE_BASE_URL
    
    def _make_request(self, endpoint, params=None):
        """Make API request to TMDB"""
        if params is None:
            params = {}
        
        params['api_key'] = self.api_key
        
        url = f"{self.base_url}/{endpoint}"
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API Error: {e}")
            return None
    
    def get_popular_movies(self, page=1):
        """Get popular movies"""
        data = self._make_request('movie/popular', {'page': page})
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_top_rated_movies(self, page=1):
        """Get top rated movies"""
        data = self._make_request('movie/top_rated', {'page': page})
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_trending_movies(self, time_window='week'):
        """Get trending movies (day or week)"""
        data = self._make_request(f'trending/movie/{time_window}')
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def search_movies(self, query):
        """Search for movies"""
        data = self._make_request('search/movie', {'query': query})
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_movie_details(self, movie_id):
        """Get detailed information about a movie"""
        data = self._make_request(f'movie/{movie_id}')
        
        if not data:
            return None
        
        # Get additional details
        credits = self._make_request(f'movie/{movie_id}/credits')
        
        movie_info = self._format_movie(data)
        
        # Add director
        if credits:
            directors = [crew['name'] for crew in credits.get('crew', []) 
                        if crew['job'] == 'Director']
            movie_info['director'] = directors[0] if directors else 'Unknown'
            
            # Add cast
            cast = [actor['name'] for actor in credits.get('cast', [])[:5]]
            movie_info['cast'] = cast
        
        return movie_info
    
    def get_movie_recommendations(self, movie_id):
        """Get TMDB's recommendations for a movie"""
        data = self._make_request(f'movie/{movie_id}/recommendations')
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_similar_movies(self, movie_id):
        """Get similar movies"""
        data = self._make_request(f'movie/{movie_id}/similar')
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_movies_by_genre(self, genre_id, page=1):
        """Get movies by genre"""
        data = self._make_request('discover/movie', {
            'with_genres': genre_id,
            'page': page,
            'sort_by': 'popularity.desc'
        })
        
        if not data:
            return []
        
        movies = []
        for movie in data.get('results', []):
            movies.append(self._format_movie(movie))
        
        return movies
    
    def get_genres(self):
        """Get list of genres"""
        data = self._make_request('genre/movie/list')
        
        if not data:
            return []
        
        return data.get('genres', [])
    
    def _format_movie(self, movie_data):
        """Format movie data into consistent structure"""
        return {
            'movie_id': movie_data.get('id'),
            'title': movie_data.get('title', 'Unknown'),
            'original_title': movie_data.get('original_title', ''),
            'overview': movie_data.get('overview', ''),
            'release_date': movie_data.get('release_date', ''),
            'year': int(movie_data.get('release_date', '0000')[:4]) if movie_data.get('release_date') else 0,
            'rating': round(movie_data.get('vote_average', 0), 1),
            'vote_count': movie_data.get('vote_count', 0),
            'popularity': movie_data.get('popularity', 0),
            'genre_ids': movie_data.get('genre_ids', []),
            'poster_path': self.image_base_url + movie_data.get('poster_path', '') if movie_data.get('poster_path') else None,
            'backdrop_path': self.image_base_url + movie_data.get('backdrop_path', '') if movie_data.get('backdrop_path') else None,
            'language': movie_data.get('original_language', 'en')
        }
    
    def create_movies_dataframe(self, movies_list):
        """Convert movies list to pandas DataFrame"""
        if not movies_list:
            return pd.DataFrame()
        
        df = pd.DataFrame(movies_list)
        
        # Add genre names
        genres_map = {g['id']: g['name'] for g in self.get_genres()}
        
        def get_genre_names(genre_ids):
            if not genre_ids:
                return 'Unknown'
            return ', '.join([genres_map.get(gid, 'Unknown') for gid in genre_ids[:3]])
        
        df['genre'] = df['genre_ids'].apply(get_genre_names)
        
        return df


def fetch_tmdb_dataset(num_pages=5):
    """
    Fetch a dataset of movies from TMDB
    
    Args:
        num_pages (int): Number of pages to fetch (20 movies per page)
        
    Returns:
        DataFrame: Movies dataset
    """
    client = TMDBClient()
    
    print(f"Fetching movies from TMDB API...")
    
    all_movies = []
    
    # Fetch popular movies
    for page in range(1, num_pages + 1):
        print(f"Fetching page {page}/{num_pages}...")
        movies = client.get_popular_movies(page=page)
        all_movies.extend(movies)
    
    # Create DataFrame
    df = client.create_movies_dataframe(all_movies)
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['movie_id'])
    
    print(f"✅ Fetched {len(df)} unique movies")
    
    return df


def save_tmdb_data(df, filename='tmdb_movies.csv'):
    """Save TMDB data to CSV"""
    df.to_csv(filename, index=False)
    print(f"💾 Saved to {filename}")


def load_tmdb_data(filename='tmdb_movies.csv'):
    """Load TMDB data from CSV"""
    try:
        df = pd.read_csv(filename)
        print(f"✅ Loaded {len(df)} movies from {filename}")
        return df
    except FileNotFoundError:
        print(f"❌ File {filename} not found")
        return None


# TMDB Genre IDs
TMDB_GENRES = {
    28: 'Action',
    12: 'Adventure',
    16: 'Animation',
    35: 'Comedy',
    80: 'Crime',
    99: 'Documentary',
    18: 'Drama',
    10751: 'Family',
    14: 'Fantasy',
    36: 'History',
    27: 'Horror',
    10402: 'Music',
    9648: 'Mystery',
    10749: 'Romance',
    878: 'Science Fiction',
    10770: 'TV Movie',
    53: 'Thriller',
    10752: 'War',
    37: 'Western'
}


if __name__ == "__main__":
    print("="*70)
    print("TMDB API CLIENT - DEMO")
    print("="*70)
    
    # Check if API key is set
    if not TMDB_API_KEY or TMDB_API_KEY == 'YOUR_API_KEY_HERE':
        print("\n⚠️  TMDB API Key not set!")
        print("\n📝 To use TMDB API:")
        print("1. Get free API key from: https://www.themoviedb.org/settings/api")
        print("2. Set environment variable: export TMDB_API_KEY='your_key'")
        print("3. Or edit tmdb_api.py and replace 'YOUR_API_KEY_HERE'")
        print("\n💡 For now, the system will use the built-in movie database.")
    else:
        # Demo API usage
        client = TMDBClient()
        
        print("\n🔥 Trending Movies This Week:")
        print("-" * 70)
        trending = client.get_trending_movies()
        for movie in trending[:5]:
            print(f"• {movie['title']} ({movie['year']}) - ⭐ {movie['rating']}/10")
        
        print("\n⭐ Top Rated Movies:")
        print("-" * 70)
        top_rated = client.get_top_rated_movies()
        for movie in top_rated[:5]:
            print(f"• {movie['title']} ({movie['year']}) - ⭐ {movie['rating']}/10")
        
        print("\n🎭 Available Genres:")
        print("-" * 70)
        genres = client.get_genres()
        for genre in genres[:10]:
            print(f"• {genre['name']} (ID: {genre['id']})")
