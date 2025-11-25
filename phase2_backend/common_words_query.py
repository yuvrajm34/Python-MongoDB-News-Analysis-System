def most_common_words_by_media_type(db, media_type):
    """
    Compute the most common words for the specified media type.

    Parameters:
        db: MongoDB database connection.
        media_type (str): Media type provided by the user (news/blog).

    Returns:
        A list of dictionaries containing each word and its frequency,
        sorted by descending frequency. Includes all ties at the fifth
        position. Returns an empty list if no articles match.

    """

    if media_type is None:
        raise ValueError("Media type must be provided.")

    chosen_media_type = media_type.strip().lower()
    if chosen_media_type not in ("news", "blog"):
        raise ValueError("Media type must be 'news' or 'blog'.")

    results = db.articles.aggregate([
        {"$match": {"media-type": {"$regex": f"^{chosen_media_type}$", "$options": "i"}}},
        {"$project": {
            "words": {"$regexFindAll": {
                "input": {"$toLower": {"$ifNull": ["$content", ""]}},
                "regex": "[A-Za-z0-9_-]+"
            }}
        }},
        {"$unwind": "$words"},
        {"$group": {"_id": "$words.match", "count": {"$sum": 1}}},
        {"$setWindowFields": {
            "sortBy": {"count": -1},
            "output": {"rank": {"$rank": {}}}
        }},
        {"$match": {"rank": {"$lte": 5}}},
        {"$project": {"_id": 0, "word": "$_id", "count": 1}},
        {"$sort": {"count": -1}}
    ])

    final = []
    for entry in list(results):
        final.append({"word": entry["word"], "count": entry["count"]})

    return final