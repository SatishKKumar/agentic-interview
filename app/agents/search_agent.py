import requests

def web_search(query: str):
    """
    Search the web using DuckDuckGo Instant Answer API.
    Returns abstract text or extracted snippets.
    """
    url = "https://api.duckduckgo.com/"
    params = {
        "q": query,
        "format": "json",
        "no_redirect": 1,
        "skip_disambig": 1
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        print(f"[ERROR] Web search failed for query '{query}': {e}")
        return []

    abstract = data.get("AbstractText")
    if abstract:
        return [abstract]

    results = []
    for item in data.get("RelatedTopics", []):
        if isinstance(item, dict):
            if "Text" in item:
                results.append(item["Text"])
            if "Topics" in item:
                for sub in item["Topics"]:
                    if "Text" in sub:
                        results.append(sub["Text"])

    return results[:5] 
