# books-scraper
Python scraper for books.toscrape.com, saves the data to a CSV file

## Features
Goes through all 50 site pages and collects title and price of every book

## Installation
pip install requests beautifulsoup4

## Usage
python books_to_scrape.py

## Result
books.csv contains 1000 books plus header row, two columns (name, cost). The delimiter is ';', so the file opens correctly with Russian locale.
