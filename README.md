Project Architecture

market-intel/
│
-├── scraper/
-│   ├── twitter_scraper.py
-│   ├── rate_limiter.py
-│
-│  ├── selenium_driver.py
-│── processing/
-│   ├── cleaner.py
-│   ├── deduplicator.py
-│  ├── feature_engineering.py
-│
-│── storage/
-│ ├── parquet_store.py
-│
-│── analysis/
-│   ├── signal_generator.py
-│   ├── visualizer.py
-│
-│── utils/
-│  ├── logger.py
-│   ├── config.py
-│
-│── data/
-│  ├── sample_output.parquet
-│
-│── main.py
-│── requirements.txt
-│── README.md


# Real-Time Indian Market Intelligence System

## Overview
A Selenium-based real-time data collection and analysis system for Indian stock market discussions on Twitter/X.

## Features
- Scrapes market-related tweets without APIs
- Cleans and deduplicates data
- Stores data efficiently in Parquet
- Converts text into quantitative trading signals
- Memory-efficient visualization
- Designed for scalability (10x data)

## Setup
```bash
pip install -r requirements.txt
python main.py






