import numpy as np

def sentiment_signal(tfidf_matrix):
    signal = tfidf_matrix.mean(axis=1)
    confidence = np.std(signal)
    return signal, confidence
