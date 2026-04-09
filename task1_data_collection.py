# import required libraries
import requests               # for api call
import os                     # to save data
import json                   # to create folder
from datetime import datetime # for timestamp
import time                   # for delay



#categories with keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}



headers = {"User-Agent": "TrendPulse/1.0"}
#api urls
TOP_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"



# check keyword in title
def get_category(title):
    title = title.lower()
    for cat, words in categories.items():
        for word in words:
            if word in title:
                return cat
    return None



# fetch story IDs
try:
    response = requests.get(TOP_URL, headers=headers)
    story_ids = response.json()[:500]
except:
    print("error fetching ID's")
    story_ids = []




# loop and fetch data
results = []
count = {cat: 0 for cat in categories}

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

for sid in story_ids:
    print(f"Fetching story {story_ids}...")  
    try:
        r = requests.get(ITEM_URL.format(sid), headers=headers)
        story = r.json()
    except:
        print("Error in story", sid)
        continue



# filter and store data
    if not story or "title" not in story:
        continue

    title = story["title"]
    cat = get_category(title)

    if cat is None:
        continue

    if count[cat] >= 25:
        continue

    data = {
        "post_id": story.get("id"),
        "title": title,
        "category": cat,
        "score": story.get("score", 0),
        "num_comments": story.get("descendants", 0),
        "author": story.get("by", "unknown"),
        "collected_at": now
    }

    results.append(data)
    count[cat] += 1

    if sum(count.values()) >= 125:
        break



# sleep and pause 2 sec.
if sum(count.values()) % 25 == 0:
    time.sleep(2)


#save file
if not os.path.exists("data"):
    os.makedirs("data")

filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

with open(filename, "w") as f:
    json.dump(results, f, indent=4)



#print output
print(f"Collected {len(results)} stories. Saved to {filename}")