def route_intent(text: str):
    t = text.lower()

    if "news" in t or "today news" in t:
        return "news"

    if "weather" in t:
        return "weather"

    if "open" or "take" in t:
        return "system"

    return "chat"
