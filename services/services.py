from ddgs import DDGS


def search_news(query: str, max_results=3):
    results = []

    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append(r["body"])

    return "\n".join(results)
