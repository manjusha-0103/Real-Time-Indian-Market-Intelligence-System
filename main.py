from scraper.selenium_driver import create_driver
from scraper.twitter_scraper import scrape_tweets
from processing.cleaner import clean_text
from processing.deduplicator import deduplicate
from processing.feature_engineering import tfidf_features
from storage.parquet_store import store_parquet
from analysis.signal_generator import sentiment_signal
from analysis.visualizer import streaming_plot

def main():
    # driver = create_driver()
    # tweets = scrape_tweets(driver)
    # driver.quit()

    # tweets = deduplicate(tweets)
    # for t in tweets:
    #     t["content"] = clean_text(t["content"])

    # print(f"\n-------------------------------------------------------------\ntweets :\n{tweets} ")

    # store_parquet(tweets)

    # texts = [
    #     t["content"] 
    #     for t in tweets 
    #     if t["content"] and len(t["content"].split()) >= 3
    # ]

    # if not texts:
    #     raise ValueError("No valid text data available after cleaning")
    # tfidf = tfidf_features(texts)
    # signal, confidence = sentiment_signal(tfidf)

    # streaming_plot(signal)

    # print(f"Signal confidence: {confidence}")


    driver = create_driver()
    # tweets = scrape_tweets(driver)
    tweets = scrape_tweets()
    driver.quit()

    tweets = deduplicate(tweets)
    for t in tweets:
        t["content"] = clean_text(t["content"])

    print(f"tweets : {tweets}")
    
    if len(tweets) == 0:
        print("No tweets collected.")
        return
    else:


        store_parquet(tweets)

        texts = [t["content"] for t in tweets]


        tfidf = tfidf_features(texts)
        signal, confidence = sentiment_signal(tfidf)

        streaming_plot(signal)

        print(f"Signal confidence: {confidence}")
if __name__ == "__main__":
    main()
