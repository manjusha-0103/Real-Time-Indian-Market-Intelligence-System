def deduplicate(tweets):
    seen = set()
    unique = []

    for t in tweets:
        key = (t["username"], t["content"])
        if key not in seen:
            seen.add(key)
            unique.append(t)

    return unique
