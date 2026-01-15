import matplotlib.pyplot as plt

def streaming_plot(signal):
    plt.figure(figsize=(8, 4))
    plt.plot(signal[:200])  # sample for low memory
    plt.title("Market Sentiment Signal")
    plt.show()
