def most_common_words_by_media_type(db, media_type):
    """
    Get the most common words for the given media type.

    Parameters:
        db: MongoDB database connection.
        media_type: Media type provided by the user (expects "news" or "blog").

    Returns:
        A list of dictionaries with keys "word" and "count", sorted by
        descending frequency and then alphabetically. Includes any words tied
        at the fifth position.
    """

    normalized = media_type.strip().lower()
    if normalized not in ["news", "blog"]:
        raise ValueError("Media type must be 'news' or 'blog'.")

    words = db.articles.aggregate([
        {"$match": {"media-type": {"$regex": f"^{normalized}$", "$options": "i"}}},
        {"$project": {"_id": 0, "words": {"$regexFindAll": {"input": {"$toLower": {"$ifNull": ["$content", ""]}}, "regex": "[A-Za-z0-9_-]+"}}}},
        {"$unwind": "$words"},
        {"$group": {"_id": "$words.match", "count": {"$sum": 1}}},
        {"$sort": {"count": -1, "_id": 1}},
        {"$setWindowFields": {"sortBy": {"count": -1, "_id": 1}, "output": {"rank": {"$rank": {}}}}},
        {"$match": {"rank": {"$lte": 5}}},
        {"$project": {"_id": 0, "word": "$_id", "count": 1}},
        {"$sort": {"count": -1, "word": 1}}
    ])

    final = []
    for entry in list(words):
        final.append({"word": entry["word"], "count": entry["count"]})

    return final