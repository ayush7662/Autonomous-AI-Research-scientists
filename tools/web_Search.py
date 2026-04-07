import requests

def search_web(query):
    url = f"https://api.duckduckgo.com/?q={query}&format=json"
    data = requests.get(url).json()

    results = []

    for t in data.get("RelatedTopics", []):
        if "Text" in t:
            results.append({
                "title": t["Text"],
                "url":t.get("FirstURL", "")
            })
    return results[:5]