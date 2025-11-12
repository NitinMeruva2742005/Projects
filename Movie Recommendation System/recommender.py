"""
Movie Recommendation Algorithms
Implements multiple recommendation strategies
"""

import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors
import warnings
warnings.filterwarnings('ignore')


class ContentBasedRecommender:
    """Content-based filtering using movie features"""
    
    def __init__(self, movies_df):
        self.movies_df = movies_df
        self.similarity_matrix = None
        self._build_similarity_matrix()
    
    def _build_similarity_matrix(self):
        """Build similarity matrix based on movie features"""
        # Create feature strings
        self.movies_df['features'] = (
            self.movies_df['genre'] + ' ' +
            self.movies_df['director'] + ' ' +
            self.movies_df['year'].astype(str)
        )
        
        # Create TF-IDF matrix
        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(self.movies_df['features'])
        
        # Calculate cosine similarity
        self.similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    def recommend(self, movie_title, top_n=5):
        """
        Recommend similar movies based on content
        
        Args:
            movie_title (str): Title of the movie
            top_n (int): Number of recommendations
            
        Returns:
            DataFrame: Recommended movies
        """
        # Find movie index
        idx = self.movies_df[self.movies_df['title'] == movie_title].index
        
        if len(idx) == 0:
            return pd.DataFrame()
        
        idx = idx[0]
        
        # Get similarity scores
        sim_scores = list(enumerate(self.similarity_matrix[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = sim_scores[1:top_n+1]  # Exclude the movie itself
        
        # Get movie indices
        movie_indices = [i[0] for i in sim_scores]
        similarity_scores = [i[1] for i in sim_scores]
        
        # Return recommendations
        recommendations = self.movies_df.iloc[movie_indices].copy()
        recommendations['similarity_score'] = similarity_scores
        
        return recommendations[['title', 'genre', 'year', 'director', 'rating', 'similarity_score']]


class CollaborativeFilteringRecommender:
    """Collaborative filtering using user-item matrix"""
    
    def __init__(self, ratings_df, movies_df):
        self.ratings_df = ratings_df
        self.movies_df = movies_df
        self.user_movie_matrix = None
        self.model = None
        self._build_model()
    
    def _build_model(self):
        """Build collaborative filtering model"""
        # Create user-movie matrix
        self.user_movie_matrix = self.ratings_df.pivot_table(
            index='user_id',
            columns='movie_id',
            values='rating',
            fill_value=0
        )
        
        # Convert to sparse matrix for efficiency
        sparse_matrix = csr_matrix(self.user_movie_matrix.values)
        
        # Build KNN model
        self.model = NearestNeighbors(metric='cosine', algorithm='brute', n_neighbors=10)
        self.model.fit(sparse_matrix)
    
    def recommend_for_user(self, user_id, top_n=5):
        """
        Recommend movies for a specific user
        
        Args:
            user_id (int): User ID
            top_n (int): Number of recommendations
            
        Returns:
            DataFrame: Recommended movies
        """
        if user_id not in self.user_movie_matrix.index:
            return pd.DataFrame()
        
        # Get user's rating vector
        user_idx = self.user_movie_matrix.index.get_loc(user_id)
        user_vector = self.user_movie_matrix.iloc[user_idx].values.reshape(1, -1)
        
        # Find similar users
        distances, indices = self.model.kneighbors(user_vector, n_neighbors=11)
        similar_users = indices.flatten()[1:]  # Exclude the user itself
        
        # Get movies rated by similar users
        similar_users_ids = [self.user_movie_matrix.index[i] for i in similar_users]
        similar_users_ratings = self.ratings_df[
            self.ratings_df['user_id'].isin(similar_users_ids)
        ]
        
        # Get movies not rated by the user
        user_rated_movies = self.ratings_df[self.ratings_df['user_id'] == user_id]['movie_id'].values
        
        # Calculate average ratings from similar users
        recommendations = similar_users_ratings[
            ~similar_users_ratings['movie_id'].isin(user_rated_movies)
        ].groupby('movie_id').agg({
            'rating': ['mean', 'count']
        }).reset_index()
        
        recommendations.columns = ['movie_id', 'predicted_rating', 'num_ratings']
        
        # Sort by predicted rating and number of ratings
        recommendations['score'] = (
            recommendations['predicted_rating'] * np.log1p(recommendations['num_ratings'])
        )
        recommendations = recommendations.sort_values('score', ascending=False).head(top_n)
        
        # Merge with movie details
        recommendations = recommendations.merge(self.movies_df, on='movie_id')
        
        return recommendations[['title', 'genre', 'year', 'director', 'rating', 'predicted_rating']]
    
    def find_similar_users(self, user_id, top_n=5):
        """Find users with similar taste"""
        if user_id not in self.user_movie_matrix.index:
            return []
        
        user_idx = self.user_movie_matrix.index.get_loc(user_id)
        user_vector = self.user_movie_matrix.iloc[user_idx].values.reshape(1, -1)
        
        distances, indices = self.model.kneighbors(user_vector, n_neighbors=top_n+1)
        similar_users = indices.flatten()[1:]  # Exclude the user itself
        similarity_scores = 1 - distances.flatten()[1:]  # Convert distance to similarity
        
        similar_users_ids = [self.user_movie_matrix.index[i] for i in similar_users]
        
        return list(zip(similar_users_ids, similarity_scores))


class HybridRecommender:
    """Hybrid recommender combining content-based and collaborative filtering"""
    
    def __init__(self, movies_df, ratings_df):
        self.content_recommender = ContentBasedRecommender(movies_df)
        self.collaborative_recommender = CollaborativeFilteringRecommender(ratings_df, movies_df)
        self.movies_df = movies_df
        self.ratings_df = ratings_df
    
    def recommend(self, user_id=None, movie_title=None, top_n=5, content_weight=0.5):
        """
        Hybrid recommendation
        
        Args:
            user_id (int): User ID for collaborative filtering
            movie_title (str): Movie title for content-based filtering
            top_n (int): Number of recommendations
            content_weight (float): Weight for content-based (0-1)
            
        Returns:
            DataFrame: Recommended movies
        """
        recommendations = []
        
        # Content-based recommendations
        if movie_title:
            content_recs = self.content_recommender.recommend(movie_title, top_n=top_n*2)
            if not content_recs.empty:
                content_recs['content_score'] = content_recs['similarity_score']
                recommendations.append(content_recs)
        
        # Collaborative filtering recommendations
        if user_id:
            collab_recs = self.collaborative_recommender.recommend_for_user(user_id, top_n=top_n*2)
            if not collab_recs.empty:
                collab_recs['collab_score'] = collab_recs['predicted_rating'] / 10.0  # Normalize
                recommendations.append(collab_recs)
        
        if not recommendations:
            return pd.DataFrame()
        
        # Combine recommendations
        if len(recommendations) == 2:
            # Merge both
            combined = pd.merge(
                recommendations[0], 
                recommendations[1], 
                on=['title', 'genre', 'year', 'director', 'rating'],
                how='outer'
            )
            
            # Fill missing scores with 0
            combined['content_score'] = combined['content_score'].fillna(0)
            combined['collab_score'] = combined['collab_score'].fillna(0)
            
            # Calculate hybrid score
            combined['hybrid_score'] = (
                content_weight * combined['content_score'] +
                (1 - content_weight) * combined['collab_score']
            )
            
            combined = combined.sort_values('hybrid_score', ascending=False).head(top_n)
            return combined[['title', 'genre', 'year', 'director', 'rating', 'hybrid_score']]
        else:
            # Return single recommendation type
            return recommendations[0].head(top_n)


class PopularityRecommender:
    """Simple popularity-based recommender"""
    
    def __init__(self, movies_df, ratings_df):
        self.movies_df = movies_df
        self.ratings_df = ratings_df
    
    def recommend(self, top_n=10, genre=None, min_ratings=5):
        """
        Recommend popular movies
        
        Args:
            top_n (int): Number of recommendations
            genre (str): Filter by genre
            min_ratings (int): Minimum number of ratings required
            
        Returns:
            DataFrame: Popular movies
        """
        # Calculate movie statistics
        movie_stats = self.ratings_df.groupby('movie_id').agg({
            'rating': ['mean', 'count']
        }).reset_index()
        
        movie_stats.columns = ['movie_id', 'avg_rating', 'num_ratings']
        
        # Filter by minimum ratings
        movie_stats = movie_stats[movie_stats['num_ratings'] >= min_ratings]
        
        # Calculate popularity score
        movie_stats['popularity_score'] = (
            movie_stats['avg_rating'] * np.log1p(movie_stats['num_ratings'])
        )
        
        # Merge with movie details
        popular = movie_stats.merge(self.movies_df, on='movie_id')
        
        # Filter by genre if specified
        if genre:
            popular = popular[popular['genre'] == genre]
        
        # Sort and return
        popular = popular.sort_values('popularity_score', ascending=False).head(top_n)
        
        return popular[['title', 'genre', 'year', 'director', 'rating', 'avg_rating', 'num_ratings']]


def get_genre_recommendations(movies_df, ratings_df, user_id, top_n=5):
    """Recommend movies based on user's favorite genres"""
    # Get user's ratings
    user_ratings = ratings_df[ratings_df['user_id'] == user_id].merge(
        movies_df, on='movie_id'
    )
    
    if user_ratings.empty:
        return pd.DataFrame()
    
    # Find favorite genres
    genre_preferences = user_ratings.groupby('genre')['rating'].mean().sort_values(ascending=False)
    favorite_genre = genre_preferences.index[0]
    
    # Get highly rated movies from favorite genre
    genre_movies = movies_df[movies_df['genre'] == favorite_genre]
    
    # Exclude already rated movies
    rated_movie_ids = user_ratings['movie_id'].values
    genre_movies = genre_movies[~genre_movies['movie_id'].isin(rated_movie_ids)]
    
    # Sort by rating
    recommendations = genre_movies.sort_values('rating', ascending=False).head(top_n)
    
    return recommendations[['title', 'genre', 'year', 'director', 'rating']]


if __name__ == "__main__":
    from movie_data import generate_movie_dataset, generate_user_ratings
    
    print("="*60)
    print("MOVIE RECOMMENDATION SYSTEM - RECOMMENDER MODULE")
    print("="*60)
    
    # Generate data
    movies = generate_movie_dataset()
    ratings = generate_user_ratings(num_users=50, num_ratings_per_user=10)
    
    print("\n1️⃣  CONTENT-BASED RECOMMENDATIONS")
    print("-" * 60)
    content_rec = ContentBasedRecommender(movies)
    recs = content_rec.recommend("The Dark Knight", top_n=5)
    print("\nMovies similar to 'The Dark Knight':")
    print(recs)
    
    print("\n\n2️⃣  COLLABORATIVE FILTERING RECOMMENDATIONS")
    print("-" * 60)
    collab_rec = CollaborativeFilteringRecommender(ratings, movies)
    recs = collab_rec.recommend_for_user(user_id=1, top_n=5)
    print("\nRecommendations for User 1:")
    print(recs)
    
    print("\n\n3️⃣  POPULARITY-BASED RECOMMENDATIONS")
    print("-" * 60)
    pop_rec = PopularityRecommender(movies, ratings)
    recs = pop_rec.recommend(top_n=5)
    print("\nMost Popular Movies:")
    print(recs)
