import csv
import time
import requests
from bs4 import BeautifulSoup

def scrape_and_save_reddit(subreddit_name):
    url = f"https://old.reddit.com/r/{subreddit_name}/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    print(f"Sending request to {url}...")
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Raises an error if the request fails
    except requests.exceptions.RequestException as e:
        print(f"Network error encountered: {e}")
        return

    soup = BeautifulSoup(response.text, "lxml")
    posts = soup.find_all("div", class_="thing")
    
    filename = f"{subreddit_name}_trends.csv"
    print(f"Parsing {len(posts)} threads and exporting to {filename}...")

    # Open a CSV file to write data
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        # Write the header row
        writer.writerow(["Rank", "Title", "Score", "Comments"])
        
        for rank, post in enumerate(posts[:10], 1):
            title_element = post.find("a", class_="title")
            title = title_element.text if title_element else "No Title Found"
            
            score_element = post.find("div", class_="score unvoted")
            score = score_element.text.strip() if score_element else "0"
            if not score or score.lower() == "•": 
                score = "0"
            
            comment_element = post.find("a", class_="comments")
            comments = comment_element.text.split()[0] if comment_element else "0"
            if "comment" in comments.lower():
                comments = "0"
                
            # Write the data row to the CSV file
            writer.writerow([rank, title, score, comments])

    print("Success! Data pipeline complete.")

if __name__ == "__main__":
    scrape_and_save_reddit("learnpython")