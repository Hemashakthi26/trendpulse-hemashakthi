import requests
import json
import os
import time
from datetime import datetime

headers = {"User-Agent": "TrendPulse/1.0"}

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

keywords = {
    "technology": ["tech", "ai", "software", "computer", "programming"],
    "worldnews": ["world", "politics", "government", "war"],
    "sports": ["sport", "match", "football", "cricket"],
    "science": ["science", "research", "space", "physics"],
    "entertainment": ["movie", "music", "film", "show"]
}
MAX_PER_CATEGORY = 25
def categorize(title):
    title = title.lower()
    for category, words in keywords.items():
        for word in words:
            if word in title:
                return category
    return None
def fetch_top_story_ids():
    try:
        response = requests.get(TOP_STORIES_URL, headers=headers)
        response.raise_for_status()
        return response.json()[:500]
    except Exception as e:
        print("Failed to fetch top stories:", e)
        return []
def fetch_story(story_id):
    try:
        response = requests.get(ITEM_URL.format(story_id), headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception:
        print(f"Skipping story {story_id}")
        return None


def main():

    print("Collecting stories from HackerNews...")
    story_ids = fetch_top_story_ids()
    collected = []
    category_count = {cat: 0 for cat in keywords}
    for sid in story_ids:
        if all(count >= MAX_PER_CATEGORY for count in category_count.values()):
            break
        story = fetch_story(sid)
        if not story or "title" not in story:
            continue
        category = categorize(story["title"])
        if category and category_count[category] < MAX_PER_CATEGORY:
            record = {
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            collected.append(record)
            category_count[category] += 1
            if len(collected) % 25 == 0:
                time.sleep(2)

    os.makedirs("data", exist_ok=True)

    today = datetime.now().strftime("%Y%m%d")
    filename = f"data/trends_{today}.json"

    with open(filename, "w") as f:
        json.dump(collected, f, indent=4)

    print(f"Collected {len(collected)} stories. Saved to {filename}")
if __name__ == "__main__":
    main()