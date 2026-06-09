# 🎬 Movie Recommendation System

A simple AI-powered Movie Recommendation System built using Python and Content-Based Filtering. The system suggests similar movies based on their genres using Natural Language Processing (NLP) techniques and Cosine Similarity.

## 📌 Features

* Recommend movies based on user preferences
* Content-based filtering approach
* Uses movie genres to find similarities
* Fast and easy-to-use recommendation engine
* Beginner-friendly implementation

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* CountVectorizer
* Cosine Similarity

## 📂 Project Structure

```
Movie-Recommendation-System/
│
├── recommendation_system.py
├── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Movie-Recommendation-System.git
```

2. Navigate to the project folder:

```bash
cd Movie-Recommendation-System
```

3. Install the required libraries:

```bash
pip install pandas scikit-learn
```

## ▶️ Usage

Run the Python file:

```bash
python recommendation_system.py
```

Enter a movie name when prompted:

```bash
Enter a movie name: Inception
```

Example Output:

```bash
Recommended Movies:

Interstellar
The Matrix
Avatar
John Wick
The Dark Knight
```

## 🔍 How It Works

1. A dataset containing movie names and genres is created.
2. Genres are converted into numerical vectors using CountVectorizer.
3. Cosine Similarity is calculated between all movies.
4. When a user enters a movie name, the system finds and recommends the most similar movies.

## 🚀 Future Enhancements

* Add a larger movie dataset
* Integrate collaborative filtering
* Build a web interface using Flask or Django
* Connect with real movie APIs
* Include movie ratings and reviews

## 🎯 Learning Outcomes

This project helps in understanding:

* Recommendation Systems
* Content-Based Filtering
* Natural Language Processing Basics
* Feature Extraction
* Cosine Similarity
* Machine Learning Fundamentals
