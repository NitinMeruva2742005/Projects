"""
Movie Recommendation System - Main Application
Interactive CLI for movie recommendations
"""

from movie_data import (
    generate_movie_dataset,
    generate_user_ratings,
    get_popular_movies,
    get_movies_by_genre,
    get_user_profile
)
from recommender import (
    ContentBasedRecommender,
    CollaborativeFilteringRecommender,
    HybridRecommender,
    PopularityRecommender,
    get_genre_recommendations
)
from tmdb_api import TMDBClient, fetch_tmdb_dataset, TMDB_API_KEY
import pandas as pd
import os


def print_separator():
    print("\n" + "="*70 + "\n")


def print_movies(movies_df, title="Movies"):
    """Pretty print movies"""
    print(f"\n{title}")
    print("-" * 70)
    
    if movies_df.empty:
        print("No movies found.")
        return
    
    for idx, movie in movies_df.iterrows():
        print(f"\n🎬 {movie['title']} ({movie['year']})")
        print(f"   Genre: {movie['genre']}")
        if 'director' in movie:
            print(f"   Director: {movie['director']}")
        if 'rating' in movie:
            print(f"   Rating: ⭐ {movie['rating']}/10")
        if 'predicted_rating' in movie:
            print(f"   Predicted Rating: ⭐ {movie['predicted_rating']:.1f}/10")
        if 'similarity_score' in movie:
            print(f"   Similarity: {movie['similarity_score']:.2f}")


def main_menu():
    """Display main menu"""
    print_separator()
    print("🎬 MOVIE RECOMMENDATION SYSTEM")
    print_separator()
    print("1. Get Content-Based Recommendations (Similar Movies)")
    print("2. Get Personalized Recommendations (For You)")
    print("3. Get Popular Movies")
    print("4. Browse Movies by Genre")
    print("5. View User Profile")
    print("6. Get Hybrid Recommendations")
    print("7. Exit")
    print_separator()


def content_based_menu(movies_df):
    """Content-based recommendations"""
    print_separator()
    print("📊 CONTENT-BASED RECOMMENDATIONS")
    print_separator()
    
    print("\nAvailable movies:")
    for idx, movie in movies_df.iterrows():
        print(f"  • {movie['title']} ({movie['year']}) - {movie['genre']}")
    
    movie_title = input("\nEnter movie title: ").strip()
    
    recommender = ContentBasedRecommender(movies_df)
    recommendations = recommender.recommend(movie_title, top_n=5)
    
    if recommendations.empty:
        print(f"\n❌ Movie '{movie_title}' not found!")
    else:
        print_movies(recommendations, f"Movies similar to '{movie_title}':")


def collaborative_filtering_menu(ratings_df, movies_df):
    """Collaborative filtering recommendations"""
    print_separator()
    print("👥 PERSONALIZED RECOMMENDATIONS")
    print_separator()
    
    user_id = int(input("Enter your User ID (1-100): "))
    
    # Show user profile
    profile = get_user_profile(user_id, ratings_df, movies_df)
    
    if not profile:
        print(f"\n❌ User {user_id} not found!")
        return
    
    print(f"\n👤 User {user_id} Profile:")
    print(f"   Total ratings: {profile['num_ratings']}")
    print(f"   Average rating: {profile['avg_rating']:.2f}")
    print(f"   Favorite genres: {', '.join(profile['favorite_genres'].keys())}")
    
    print("\n📽️  Your recent ratings:")
    for movie in profile['rated_movies'][:5]:
        print(f"   • {movie['title']} ({movie['genre']}) - ⭐ {movie['rating']}/10")
    
    # Get recommendations
    recommender = CollaborativeFilteringRecommender(ratings_df, movies_df)
    recommendations = recommender.recommend_for_user(user_id, top_n=5)
    
    if recommendations.empty:
        print("\n❌ Not enough data to generate recommendations!")
    else:
        print_movies(recommendations, "\n🎯 Recommended for you:")


def popularity_menu(movies_df, ratings_df):
    """Popular movies"""
    print_separator()
    print("🔥 POPULAR MOVIES")
    print_separator()
    
    print("1. All genres")
    print("2. Filter by genre")
    
    choice = input("\nChoice: ").strip()
    
    recommender = PopularityRecommender(movies_df, ratings_df)
    
    if choice == '2':
        genres = movies_df['genre'].unique()
        print(f"\nAvailable genres: {', '.join(genres)}")
        genre = input("Enter genre: ").strip()
        recommendations = recommender.recommend(top_n=10, genre=genre)
    else:
        recommendations = recommender.recommend(top_n=10)
    
    print_movies(recommendations, "Most Popular Movies:")


def browse_by_genre_menu(movies_df):
    """Browse movies by genre"""
    print_separator()
    print("🎭 BROWSE BY GENRE")
    print_separator()
    
    genres = movies_df['genre'].unique()
    print("\nAvailable genres:")
    for i, genre in enumerate(genres, 1):
        print(f"  {i}. {genre}")
    
    choice = input("\nSelect genre number: ").strip()
    
    try:
        genre_idx = int(choice) - 1
        if 0 <= genre_idx < len(genres):
            genre = genres[genre_idx]
            movies = get_movies_by_genre(movies_df, genre)
            print_movies(movies.head(10), f"{genre} Movies:")
        else:
            print("❌ Invalid choice!")
    except ValueError:
        print("❌ Invalid input!")


def user_profile_menu(ratings_df, movies_df):
    """View user profile"""
    print_separator()
    print("👤 USER PROFILE")
    print_separator()
    
    user_id = int(input("Enter User ID: "))
    
    profile = get_user_profile(user_id, ratings_df, movies_df)
    
    if not profile:
        print(f"\n❌ User {user_id} not found!")
        return
    
    print(f"\n👤 User {user_id} Profile")
    print("-" * 70)
    print(f"Total ratings: {profile['num_ratings']}")
    print(f"Average rating: {profile['avg_rating']:.2f}/10")
    
    print(f"\n🎭 Favorite Genres:")
    for genre, rating in profile['favorite_genres'].items():
        print(f"   • {genre}: ⭐ {rating:.2f}")
    
    print(f"\n🎬 Favorite Directors:")
    for director, rating in profile['favorite_directors'].items():
        print(f"   • {director}: ⭐ {rating:.2f}")
    
    print(f"\n📽️  All Rated Movies ({profile['num_ratings']}):")
    for movie in profile['rated_movies']:
        print(f"   • {movie['title']} ({movie['genre']}) - ⭐ {movie['rating']}/10")


def hybrid_menu(ratings_df, movies_df):
    """Hybrid recommendations"""
    print_separator()
    print("🎯 HYBRID RECOMMENDATIONS")
    print_separator()
    
    user_id = int(input("Enter your User ID: "))
    
    print("\nSelect a movie you liked:")
    for idx, movie in movies_df.head(10).iterrows():
        print(f"  • {movie['title']}")
    
    movie_title = input("\nEnter movie title: ").strip()
    
    recommender = HybridRecommender(movies_df, ratings_df)
    recommendations = recommender.recommend(
        user_id=user_id,
        movie_title=movie_title,
        top_n=5,
        content_weight=0.5
    )
    
    if recommendations.empty:
        print("\n❌ Could not generate recommendations!")
    else:
        print_movies(recommendations, "\n🎯 Hybrid Recommendations:")


def main():
    """Main application loop"""
    print_separator()
    print("🎬 MOVIE RECOMMENDATION SYSTEM")
    print_separator()
    
    # Check if TMDB API is available
    use_tmdb = False
    if TMDB_API_KEY and TMDB_API_KEY != 'YOUR_API_KEY_HERE':
        print("🌐 TMDB API detected!")
        choice = input("Use TMDB API for real movie data? (y/n): ").strip().lower()
        if choice == 'y':
            use_tmdb = True
    
    # Load data
    if use_tmdb:
        print("\n📡 Fetching movies from TMDB API...")
        try:
            movies_df = fetch_tmdb_dataset(num_pages=3)  # 60 movies
            ratings_df = generate_user_ratings(num_users=100, num_ratings_per_user=15)
            print(f"✅ Loaded {len(movies_df)} movies from TMDB and {len(ratings_df)} ratings")
        except Exception as e:
            print(f"❌ TMDB API Error: {e}")
            print("📦 Falling back to built-in database...")
            movies_df = generate_movie_dataset()
            ratings_df = generate_user_ratings(num_users=100, num_ratings_per_user=15)
            print(f"✅ Loaded {len(movies_df)} movies and {len(ratings_df)} ratings")
    else:
        print("📦 Loading built-in movie database...")
        movies_df = generate_movie_dataset()
        ratings_df = generate_user_ratings(num_users=100, num_ratings_per_user=15)
        print(f"✅ Loaded {len(movies_df)} movies and {len(ratings_df)} ratings")
    
    while True:
        main_menu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            content_based_menu(movies_df)
        elif choice == '2':
            collaborative_filtering_menu(ratings_df, movies_df)
        elif choice == '3':
            popularity_menu(movies_df, ratings_df)
        elif choice == '4':
            browse_by_genre_menu(movies_df)
        elif choice == '5':
            user_profile_menu(ratings_df, movies_df)
        elif choice == '6':
            hybrid_menu(ratings_df, movies_df)
        elif choice == '7':
            print("\n👋 Thank you for using Movie Recommendation System!")
            print_separator()
            break
        else:
            print("\n❌ Invalid choice! Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
