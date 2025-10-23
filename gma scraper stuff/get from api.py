import requests
import os
import json
from collections import defaultdict

def fetch_articles(start, end):
    base_url = "https://data.gmanetwork.com/gno/widgets/grid_reverse_listing/story_money/{}.gz"
    articles_by_month = defaultdict(list)
    
    for i in range(start, end + 1):
        url = base_url.format(i)
        print(f"Fetching: {url}")
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                if "data" in data:
                    for article in data["data"]:
                        if article["status"] == "1":  # Filter active articles only
                            date = article["publish_date"]
                            title = article["title"]
                            permalink = f"https://www.gmanetwork.com/news/{article['permanent_url']}" if "permanent_url" in article else f"https://www.gmanetwork.com/news/archives/{article['link']}"
                            
                            # Extract Year-Month for categorization
                            month, day, year = date.split()
                            file_key = f"{year}_{month}"
                            articles_by_month[file_key].append(f"Permanent URL: {permalink}\nDate: {date}\nTitle: {title}\n\n")
            else:
                print(f"Failed to fetch {url}: {response.status_code}")
        except Exception as e:
            print(f"Error fetching {url}: {e}")

    # Save results to .txt files
    output_dir = r"C:\Users\USER\scraped_gma4"
    os.makedirs(output_dir, exist_ok=True)
    
    for month, articles in articles_by_month.items():
        file_path = os.path.join(output_dir, f"{month}.txt")
        with open(file_path, "w", encoding="utf-8") as file:
            file.writelines(articles)
        print(f"Saved: {file_path}")

if __name__ == "__main__":
    fetch_articles(390, 1600)  # 1600 ceil