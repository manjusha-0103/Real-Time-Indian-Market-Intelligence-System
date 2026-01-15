# from datetime import datetime, timedelta
# from selenium.webdriver.common.by import By
# from scraper.rate_limiter import human_delay
# # import undetected_chromedriver as uc
# from playwright.sync_api import sync_playwright

# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import os
# import time
# import re
# import pandas as pd
# from dotenv import load_dotenv
# load_dotenv()
# from pathlib import Path





# user = os.getenv("TWITTER_USER")
# password = os.getenv("TWITTER_PASSWORD")


# # ================= CONFIG =================
# MAX_TWEETS = 2000
# SCROLL_PAUSE = 2
# REFRESH_INTERVAL = 180   # 3 minutes
# OUTPUT_FILE = "indian_stock_tweets.csv"

# QUERY = (
#     "(#nifty50 OR #sensex OR #intraday OR #banknifty "
#     "OR $NIFTY OR $BANKNIFTY) lang:en"
# )

# SEARCH_URL = f"https://twitter.com/search?q={QUERY}&f=live"

# # os.environ.pop("TWITTER_USER", None)
# # os.environ.pop("TWITTER_PASS", None)

# # USERNAME = os.getenv("TWITTER_USER")
# # PASSWORD = os.getenv("TWITTER_PASS")

# # print(f"USERNAME : {USERNAME}, PASSWORD : {PASSWORD}")


# # USERNAME = "Manjusha0103"
# # PASSWORD = "Pass@12345"

# # with sync_playwright() as p:
# #     browser = p.chromium.launch(headless=False)
# #     context = browser.new_context()
# #     page = context.new_page()

# #     page.goto("https://twitter.com/login")

# #     # Enter username
# #     page.locator('input[name="text"]').wait_for(timeout=60000)
# #     # page.fill('input[name="text"]', USERNAME)
# #     page.keyboard.press("Enter")

# #     time.sleep(2)  # wait for next page to load

# #     # Enter password
# #     password_input = page.locator('input[name="password"]')
# #     password_input.wait_for(state='visible', timeout=60000)
# #     # password_input.fill(PASSWORD)
# #     page.keyboard.press("Enter")

# #     time.sleep(5)  # wait for login to complete
# #     print("Login attempt finished")

#     # browser.close()

# # USER_PROFILE = Path(r"C:\Users\DELL\AppData\Local\Google\Chrome\User Data")  # your Chrome profile


# HASHTAGS = "(#nifty50 OR #sensex OR #intraday OR #banknifty) lang:en"


# # options = uc.ChromeOptions()
# # options.add_argument("--disable-blink-features=AutomationControlled")

# # driver = uc.Chrome(options=options)
# # driver.get("https://twitter.com/login")

# def extract_hashtags(text):
#     return re.findall(r"#\w+", text)

# def extract_mentions(text):
#     return re.findall(r"@\w+", text)

# def scrape_tweets(driver, max_tweets=2000):

#     USER_PROFILE = r"C:\Users\DELL\OneDrive\Desktop\chrome_profile_copy"

#     with sync_playwright() as p:
#         browser = p.chromium.launch_persistent_context(
#             user_data_dir=str(USER_PROFILE),  # reuses your real Chrome
#             headless=False,
#             viewport={"width": 1280, "height": 720},
#         )

#         page = browser.new_page()
#         # page.goto("https://twitter.com/home")
    
#         tweets = []
#         query = " OR ".join(HASHTAGS)
#         # url = f"https://twitter.com/search?q={query}&f=live"
#         url = "https://twitter.com/search?q=(#nifty50 OR #sensex OR #intraday OR #banknifty)&f=live"

#         driver.get(url)
#         human_delay(5, 8)

#         last_height = driver.execute_script("return document.body.scrollHeight")

#         while len(tweets) < max_tweets:
#             cards = driver.find_elements(By.XPATH, "//article")

#             for card in cards:
#                 try:
#                     content = card.text
#                     tweets.append({
#                         "username": content.split("\n")[0],
#                         "timestamp": datetime.utcnow(),
#                         "content": content,
#                         "hashtags": extract_hashtags(content),
#                         "mentions": extract_mentions(content),
#                         "likes": 0,
#                         "retweets": 0,
#                         "replies": 0
#                     })
#                 except Exception:
#                     continue

#             driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#             human_delay()
#             new_height = driver.execute_script("return document.body.scrollHeight")

#             if new_height == last_height:
#                 break
#             last_height = new_height

#         return tweets[:max_tweets]

from playwright.sync_api import sync_playwright
import os
from datetime import datetime,timedelta
import re
import time
import random
from scraper.selenium_driver import create_driver
from selenium.webdriver.common.by import By

HASHTAGS = ["#nifty50", "#sensex", "#intraday", "#banknifty"]
# USERNAME = os.getenv("TWITTER_USER")
# PASSWORD = os.getenv("TWITTER_PASS")

USERNAME = "Add your own data"
PASSWORD = "Add your own data"

# print(f"USERNAME : {USERNAME}, PASSWORD : {PASSWORD}")

def extract_hashtags(text):
    return re.findall(r"#\w+", text)

def extract_mentions(text):
    return re.findall(r"@\w+", text)

def human_delay(a=2, b=5):
    time.sleep(a + (b - a) * 0.5)

def scrape_tweets(max_tweets=2000):
    # with sync_playwright() as p:
    #     browser = p.chromium.launch(headless=False)
    #     page = browser.new_page(viewport={"width":1280, "height":720})
        
    #     # --- LOGIN ---
    #     page.goto("https://twitter.com/login")
        
    #     # Wait for username input
    #     page.locator('input[name="text"]').wait_for(state="visible", timeout=15000)
    #     page.locator('input[name="text"]').fill(USERNAME)
    #     page.keyboard.press("Enter")
        
    #     # Wait for password input
    #     page.locator('input[name="password"]').wait_for(state="visible", timeout=15000)
    #     page.locator('input[name="password"]').fill(PASSWORD)
    #     page.keyboard.press("Enter")
        
    #     # Wait for home page to load
    #     page.wait_for_url("https://twitter.com/home", timeout=20000)
        
    #     # --- SEARCH ---
    #     query = " OR ".join(HASHTAGS)
    #     url = f"https://twitter.com/search?q=({query})&f=live"
    #     page.goto(url)
    #     page.wait_for_timeout(3000)

    #     # --- SCRAPE ---
    #     tweets = []
    #     last_height = page.evaluate("document.body.scrollHeight")

    #     while len(tweets) < max_tweets:
    #         cards = page.locator("article").all()
    #         for card in cards:
    #             try:
    #                 content = card.inner_text()
    #                 tweets.append({
    #                     "username": content.split("\n")[0],
    #                     "timestamp": datetime.utcnow(),
    #                     "content": content,
    #                     "hashtags": extract_hashtags(content),
    #                     "mentions": extract_mentions(content),
    #                     "likes": 0,
    #                     "retweets": 0,
    #                     "replies": 0
    #                 })
    #             except:
    #                 continue

    #         page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
    #         human_delay()
    #         new_height = page.evaluate("document.body.scrollHeight")
    #         if new_height == last_height:
    #             break
    #         last_height = new_height

    #     browser.close()
    #     return tweets[:max_tweets]
    # with sync_playwright() as p:
    #     browser = p.chromium.launch(headless=False)
    #     page = browser.new_page()
    #     page.goto("https://twitter.com/search?q=(#nifty50 OR #sensex OR #intraday OR #banknifty)&f=live")
        
    #     tweets = []
    #     # Your scrolling and scraping logic here using page.locator(...) instead of Selenium
        
    #     browser.close()
    #     return tweets[:max_tweets]

    SEARCH_URL= "https://twitter.com/search?q=(#nifty50 OR #sensex OR #intraday OR #banknifty)&f=live"
    driver = create_driver()
    
    # Login first
    driver.get("https://twitter.com/login")
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.NAME, "text"))
    )
    driver.find_element(By.NAME, "text").send_keys(USERNAME)
    driver.find_element(By.XPATH, '//span[text()="Next"]').click()
    time.sleep(2)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, '//span[text()="Log in"]').click()
    time.sleep(5)
    
    # Go to search page
    # SEARCH_URL = f"https://twitter.com/search?q={hashtag}&f=live"
    driver.get(SEARCH_URL)
    
    tweets = []
    seen = set()
    
    last_height = driver.execute_script("return document.body.scrollHeight")
    
    while len(tweets) < max_tweets:
        articles = driver.find_elements(By.XPATH, "//article")
        
        for a in articles:
            try:
                text = a.text
                if text in seen:
                    continue
                seen.add(text)
                
                timestamp_el = a.find_element(By.TAG_NAME, "time")
                timestamp = timestamp_el.get_attribute("datetime")
                
                tweets.append({
                    "hashtag": hashtag,
                    "content": text,
                    "timestamp": timestamp
                })
            except Exception:
                continue
        
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(random.uniform(2,4))
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
        
    driver.quit()
    return tweets

# Usage


