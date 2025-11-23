def articlesDiff(db, date):

    """
    Match documents published on the provided date (YYYY-MM-DD prefix).
    Group counts for news and blogs (case-insensitive media type).
    Compute which media type leads and by how many, or report no articles.

    Parameters:
        db: MongoDB database connection.
        date: Publication date prefix in "YYYY-MM-DD" format.

    Returns:
        A dictionary with news and blog counts, the leading media type (or
        "tie"), the difference in counts, and a message when no articles are
        available for the date.
    """

    counts = db.articles.aggregate([
        {"$match": {"published": {"$regex": f"^{date}", "$options": "i"}}},
        {"$group": {
            "_id": None,
            "news_count": {"$sum": {"$cond": [{"$eq": [{"$toLower": {"$ifNull": ["$media-type", ""]}}, "news"]}, 1, 0]}},
            "blog_count": {"$sum": {"$cond": [{"$eq": [{"$toLower": {"$ifNull": ["$media-type", ""]}}, "blog"]}, 1, 0]}}
        }},
        {"$project": {"_id": 0, "news_count": 1, "blog_count": 1}}
    ])

    values = list(counts)
    if not values:
        return {"news_count": 0, "blog_count": 0, "message": "No articles were published on this day."}

    news_total = values[0]["news_count"]
    blog_total = values[0]["blog_count"]

    if news_total == 0 and blog_total == 0:
        return {"news_count": 0, "blog_count": 0, "message": "No articles were published on this day."}

    if news_total > blog_total:
        lead = "news"
        difference = news_total - blog_total
    elif blog_total > news_total:
        lead = "blog"
        difference = blog_total - news_total
    else:
        lead = "tie"
        difference = 0

    return {
        "news_count": news_total,
        "blog_count": blog_total,
        "leading_type": lead,
        "difference": difference,
        "message": None
    }