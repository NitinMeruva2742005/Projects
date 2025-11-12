# 🎬 TMDB API Setup Guide

## Get Real Movie Data from The Movie Database!

### 📝 Step 1: Get Your Free API Key

1. **Create Account**
   - Go to https://www.themoviedb.org/
   - Click "Join TMDB" and create a free account
   - Verify your email

2. **Request API Key**
   - Go to https://www.themoviedb.org/settings/api
   - Click "Request an API Key"
   - Select "Developer"
   - Fill in the application form:
     - Application Name: "Movie Recommendation System"
     - Application URL: http://localhost (or leave blank)
     - Application Summary: "Personal movie recommendation project"
   - Accept terms and submit

3. **Copy Your API Key**
   - You'll receive an API Key (v3 auth)
   - Copy this key - you'll need it!

### 🔧 Step 2: Configure the Application

**Option 1: Environment Variable (Recommended)**
```bash
# On Mac/Linux
export TMDB_API_KEY='your_api_key_here'

# On Windows
set TMDB_API_KEY=your_api_key_here
```

**Option 2: Edit the File**
1. Open `tmdb_api.py`
2. Find line: `TMDB_API_KEY = os.environ.get('TMDB_API_KEY', 'YOUR_API_KEY_HERE')`
3. Replace `'YOUR_API_KEY_HERE'` with your actual API key
4. Save the file

### 🚀 Step 3: Run the Application

```bash
python main.py
```

When prompted:
```
🌐 TMDB API detected!
Use TMDB API for real movie data? (y/n): y
```

Type `y` and press Enter!

## 🎯 What You Get with TMDB API

### Real Movie Data
- ✅ **60+ movies** from TMDB (vs 40 built-in)
- ✅ **Real ratings** from thousands of users
- ✅ **Current movies** - always up to date
- ✅ **Movie posters** - image URLs included
- ✅ **Detailed info** - cast, crew, overview
- ✅ **Multiple genres** - accurate categorization

### Example Movies You'll Get
- Latest blockbusters
- Classic films
- International cinema
- Award winners
- Trending movies

## 📊 TMDB API Features

### Available Endpoints

1. **Popular Movies**
   ```python
   client = TMDBClient()
   movies = client.get_popular_movies()
   ```

2. **Top Rated**
   ```python
   movies = client.get_top_rated_movies()
   ```

3. **Trending**
   ```python
   movies = client.get_trending_movies('week')
   ```

4. **Search**
   ```python
   movies = client.search_movies('Inception')
   ```

5. **Movie Details**
   ```python
   details = client.get_movie_details(movie_id=550)
   ```

6. **Recommendations**
   ```python
   recs = client.get_movie_recommendations(movie_id=550)
   ```

7. **Similar Movies**
   ```python
   similar = client.get_similar_movies(movie_id=550)
   ```

8. **By Genre**
   ```python
   movies = client.get_movies_by_genre(genre_id=28)  # Action
   ```

## 🎭 TMDB Genre IDs

| ID | Genre |
|----|-------|
| 28 | Action |
| 12 | Adventure |
| 16 | Animation |
| 35 | Comedy |
| 80 | Crime |
| 18 | Drama |
| 27 | Horror |
| 10749 | Romance |
| 878 | Science Fiction |
| 53 | Thriller |

## 💡 Usage Examples

### Example 1: Fetch and Save Dataset
```python
from tmdb_api import fetch_tmdb_dataset, save_tmdb_data

# Fetch 100 movies (5 pages × 20 movies)
movies_df = fetch_tmdb_dataset(num_pages=5)

# Save to CSV
save_tmdb_data(movies_df, 'my_movies.csv')
```

### Example 2: Search for Movies
```python
from tmdb_api import TMDBClient

client = TMDBClient()
results = client.search_movies('The Matrix')

for movie in results:
    print(f"{movie['title']} ({movie['year']}) - ⭐ {movie['rating']}/10")
```

### Example 3: Get Movie Recommendations
```python
# Get recommendations for "The Dark Knight" (movie_id: 155)
recommendations = client.get_movie_recommendations(155)

for movie in recommendations[:5]:
    print(f"• {movie['title']}")
```

### Example 4: Browse by Genre
```python
# Get Action movies
action_movies = client.get_movies_by_genre(genre_id=28)

for movie in action_movies[:10]:
    print(f"{movie['title']} - ⭐ {movie['rating']}/10")
```

## 🔒 API Limits

### Free Tier
- **40 requests per 10 seconds**
- **Unlimited requests per day**
- **No credit card required**

### Best Practices
- Cache results when possible
- Don't make excessive requests
- Respect rate limits

## 🐛 Troubleshooting

### "API Key not set"
**Solution:**
- Check environment variable: `echo $TMDB_API_KEY`
- Or edit `tmdb_api.py` directly
- Make sure no extra spaces in the key

### "Invalid API key"
**Solution:**
- Verify key is correct
- Check if you copied the full key
- Make sure you're using API Key (v3 auth), not v4

### "Request timeout"
**Solution:**
- Check internet connection
- TMDB servers might be slow
- Try again in a few seconds

### "No movies returned"
**Solution:**
- Check API key is valid
- Verify endpoint URL
- Check TMDB service status

## 📚 TMDB API Documentation

- **Official Docs**: https://developers.themoviedb.org/3
- **Getting Started**: https://developers.themoviedb.org/3/getting-started
- **API Reference**: https://developers.themoviedb.org/3/movies

## 🎯 Without TMDB API

If you don't want to use TMDB API:
- The system works perfectly with built-in database
- 40 curated movies included
- All features still available
- Just select 'n' when prompted

## 🌟 Benefits of Using TMDB

### With TMDB API ✅
- Real, current movie data
- Thousands of movies available
- Always up-to-date
- Professional metadata
- Movie posters and images

### Without TMDB API 📦
- 40 curated movies
- Works offline
- No API key needed
- Faster startup
- Still fully functional

## 🚀 Quick Start Commands

```bash
# Set API key
export TMDB_API_KEY='your_key_here'

# Install dependencies
pip install requests pandas numpy scikit-learn scipy

# Run application
python main.py

# Test TMDB API
python tmdb_api.py
```

## 💡 Pro Tips

1. **Save your dataset** - Fetch once, use multiple times
2. **Use caching** - Don't re-fetch same data
3. **Explore genres** - 19 different genres available
4. **Check trending** - See what's popular now
5. **Search first** - Find specific movies easily

---

**Enjoy real movie data! 🎬🍿**
