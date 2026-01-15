# from sklearn.feature_extraction.text import TfidfVectorizer

# def tfidf_features(texts, max_features=500):
#     vectorizer = TfidfVectorizer(max_features=max_features)
#     return vectorizer.fit_transform(texts)
from sklearn.feature_extraction.text import TfidfVectorizer

def tfidf_features(texts, max_features=500):
    vectorizer = TfidfVectorizer(
        max_features=max_features,
        ngram_range=(1, 2),
        min_df=2,              # Ignore ultra-rare terms
        max_df=0.95,           # Ignore boilerplate terms
        stop_words="english"
    )
    return vectorizer.fit_transform(texts)
