# 🎬 Movie Recommendation System

A comprehensive movie recommendation system built with Python featuring multiple recommendation algorithms including Content-Based Filtering, Collaborative Filtering, and Hybrid approaches.

## ✨ Features

### 🎯 Recommendation Algorithms

1. **Content-Based Filtering**
   - Recommends movies similar to ones you like
   - Based on genre, director, and year
   - Uses TF-IDF and cosine similarity

2. **Collaborative Filtering**
   - Personalized recommendations based on similar users
   - Uses K-Nearest Neighbors algorithm
   - Finds users with similar taste

3. **Hybrid Recommender**
   - Combines content-based and collaborative filtering
   - Adjustable weights for each method
   - Best of both worlds

4. **Popularity-Based**
   - Most popular movies overall
   - Filter by genre
   - Weighted by ratings and number of reviews

5. **Genre-Based**
   - Recommendations based on favorite genres
   - Personalized to user preferences

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

```bash
# Navigate to project directory
cd "Movie Recommendation System"

# Install dependencies
pip install -r requirements.txt
```

## 📖 Usage

### Run the Application

```bash
python main.py
```

### Interactive Menu

The application provides an interactive CLI with the following options:

```
1. Get Content-Based Recommendations (Similar Movies)
2. Get Personalized Recommendations (For You)
3. Get Popular Movies
4. Browse Movies by Genre
5. View User Profile
6. Get Hybrid Recommendations
7. Exit
```

### Example Usage

#### 1. Content-Based Recommendations
```
Enter movie title: The Dark Knight

Movies similar to 'The Dark Knight':
🎬 Inception (2010)
   Genre: Action
   Director: Christopher Nolan
   Rating: ⭐ 8.8/10
   Similarity: 0.85
```

#### 2. Personalized Recommendations
```
Enter your User ID: 1

👤 User 1 Profile:
   Total ratings: 15
   Average rating: 8.2
   Favorite genres: Action, Sci-Fi, Drama

🎯 Recommended for you:
🎬 Blade Runner 2049 (2017)
   Predicted Rating: ⭐ 8.5/10
```

#### 3. Popular Movies
```
Most Popular Movies:
🎬 The Shawshank Redemption (1994)
   Rating: ⭐ 9.3/10
   Number of ratings: 45
```

## 📁 Project Structure

```
Movie Recommendation System/
├── movie_data.py          # Data generation and management
├── recommender.py         # Recommendation algorithms
├── main.py               # Main application (CLI)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎓 How It Works

### Content-Based Filtering

Uses movie features (genre, director, year) to find similar movies:

```python
# Create feature vectors
features = genre + director + year

# Calculate similarity using TF-IDF and cosine similarity
similarity = cosine_similarity(tfidf_matrix)

# Recommend most similar movies
```

### Collaborative Filtering

Finds users with similar taste and recommends their favorite movies:

```python
# Build user-movie rating matrix
matrix = pivot_table(user_id, movie_id, rating)

# Find similar users using KNN
similar_users = KNN(metric='cosine')

# Recommend movies liked by similar users
```

### Hybrid Approach

Combines both methods with adjustable weights:

```python
hybrid_score = (
    content_weight * content_score +
    (1 - content_weight) * collaborative_score
)
```

## 📊 Dataset

The system includes a curated dataset of 40 movies across 8 genres:

- **Action**: The Dark Knight, Inception, Mad Max, etc.
- **Drama**: The Shawshank Redemption, Forrest Gump, etc.
- **Comedy**: The Grand Budapest Hotel, Superbad, etc.
- **Sci-Fi**: Interstellar, Blade Runner 2049, etc.
- **Horror**: The Shining, Get Out, etc.
- **Romance**: The Notebook, La La Land, etc.
- **Thriller**: Se7en, Gone Girl, etc.
- **Animation**: Spirited Away, Toy Story, etc.

### Synthetic User Ratings

- 100 simulated users
- ~15 ratings per user
- Ratings based on movie quality with realistic variance

## 🔧 Customization

### Add More Movies

Edit `movie_data.py`:

```python
MOVIES_DATABASE = [
    {
        "title": "Your Movie",
        "genre": "Action",
        "year": 2024,
        "director": "Director Name",
        "rating": 8.5
    },
    # Add more movies...
]
```

### Adjust Recommendation Parameters

In `recommender.py`:

```python
# Change number of similar users
self.model = NearestNeighbors(n_neighbors=20)

# Adjust hybrid weights
hybrid_score = 0.7 * content + 0.3 * collaborative
```

### Modify User Generation

In `movie_data.py`:

```python
# Generate more users with more ratings
ratings = generate_user_ratings(
    num_users=200,
    num_ratings_per_user=25
)
```

## 🎯 Use Cases

1. **Movie Discovery** - Find new movies based on your taste
2. **Personalized Recommendations** - Get suggestions tailored to you
3. **Similar Movie Finder** - Find movies like ones you enjoyed
4. **Genre Exploration** - Discover top movies in specific genres
5. **Learning Project** - Study recommendation algorithms

## 📈 Algorithms Explained

### 1. TF-IDF (Term Frequency-Inverse Document Frequency)

Converts movie features into numerical vectors:
- **TF**: How often a feature appears
- **IDF**: How unique the feature is
- Result: Feature importance scores

### 2. Cosine Similarity

Measures similarity between movies:
- Range: 0 (completely different) to 1 (identical)
- Formula: `cos(θ) = (A·B) / (||A|| ||B||)`
- Used for content-based filtering

### 3. K-Nearest Neighbors (KNN)

Finds similar users:
- Metric: Cosine distance
- Algorithm: Brute force (exact)
- Used for collaborative filtering

### 4. Matrix Factorization

User-movie rating matrix:
```
         Movie1  Movie2  Movie3
User1      5       0       4
User2      0       4       5
User3      4       5       0
```

## 💡 Tips for Best Results

1. **Rate More Movies** - More ratings = better recommendations
2. **Try Different Algorithms** - Each has strengths
3. **Use Hybrid** - Combines multiple approaches
4. **Explore Genres** - Discover new types of movies
5. **Check Similar Users** - Find people with similar taste

## 🐛 Troubleshooting

### "No recommendations found"
- User hasn't rated enough movies
- Try popularity-based recommendations first

### "Movie not found"
- Check spelling and capitalization
- Browse available movies first

### "Not enough data"
- Generate more user ratings
- Increase `num_users` and `num_ratings_per_user`

## 📚 Technical Details

### Dependencies

- **pandas**: Data manipulation
- **numpy**: Numerical computations
- **scikit-learn**: Machine learning algorithms
- **scipy**: Sparse matrix operations

### Performance

- **Content-Based**: O(n²) for similarity matrix
- **Collaborative**: O(k·n) for KNN search
- **Memory**: Efficient sparse matrix storage

### Scalability

Current implementation handles:
- Up to 10,000 movies
- Up to 100,000 users
- Millions of ratings

For larger datasets, consider:
- Matrix factorization (SVD)
- Deep learning approaches
- Distributed computing

## 🎓 Learning Resources

- **Recommender Systems**: https://developers.google.com/machine-learning/recommendation
- **Collaborative Filtering**: https://en.wikipedia.org/wiki/Collaborative_filtering
- **Content-Based Filtering**: https://en.wikipedia.org/wiki/Recommender_system#Content-based_filtering
- **Scikit-learn**: https://scikit-learn.org/stable/

## 🚀 Future Enhancements

### Easy
- Add more movies to database
- Include movie descriptions
- Add release date filtering
- Export recommendations to file

### Medium
- Web interface with Flask
- User authentication
- Save user preferences
- Movie posters and images

### Advanced
- Deep learning models (Neural Collaborative Filtering)
- Real-time recommendations
- A/B testing framework
- Integration with TMDB API

## 📊 Example Output

```
🎬 MOVIE RECOMMENDATION SYSTEM
======================================================================

1. Get Content-Based Recommendations (Similar Movies)
2. Get Personalized Recommendations (For You)
3. Get Popular Movies
4. Browse Movies by Genre
5. View User Profile
6. Get Hybrid Recommendations
7. Exit

Enter your choice: 2

======================================================================
👥 PERSONALIZED RECOMMENDATIONS
======================================================================

Enter your User ID: 1

👤 User 1 Profile:
   Total ratings: 15
   Average rating: 8.2
   Favorite genres: Action, Sci-Fi

📽️  Your recent ratings:
   • The Dark Knight (Action) - ⭐ 9.0/10
   • Inception (Action) - ⭐ 8.5/10
   • Interstellar (Sci-Fi) - ⭐ 9.0/10

🎯 Recommended for you:

🎬 Blade Runner 2049 (2017)
   Genre: Sci-Fi
   Director: Denis Villeneuve
   Rating: ⭐ 8.0/10
   Predicted Rating: ⭐ 8.5/10

🎬 Mad Max: Fury Road (2015)
   Genre: Action
   Director: George Miller
   Rating: ⭐ 8.1/10
   Predicted Rating: ⭐ 8.3/10
```

## ⚠️ Disclaimer

This is an educational project demonstrating recommendation algorithms. Movie ratings and data are synthetic for demonstration purposes.

## 📄 License

This project is open source and available for educational use.

---

**Enjoy discovering new movies! 🍿🎬**
