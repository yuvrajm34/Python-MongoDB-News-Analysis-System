"""
recentArticles Method

Takes in a source name and returns a set of articles to display (title) and their
publication date. The set of articles is capped at 5 of the most recent articles 
unless there are publication date ties at position 5 in which all articles are
displayed in position 5. The set of articles is ordered from most recent to 
least recent.

"""
def recentArticles(source, collection):

    """
    Match documents with the source first.
    Sort the documents from most recent to least recent.
    Perform window operations:
        - Sort by publication dates again
        - Output documents with an additional field, the cutoff value
          which is assign based on the window of the first 5 documents
    Re-filter the documents but now compare the published date with the cutoff date.
        - Documents with a date that is bigger or equal to the cut off are the most recent.
    Project the correct fields.
    Sort again just in case. 
    """

    articles = collection.aggregate([
        {"$match" : {"source": source}},
        {"$sort" : {"published": -1}},
        {"$setWindowFields": {
            "sortBy": {"published": -1},
            "output": {
                "cutoff": {
                    "$lastvalue": "$published",
                    "window": {"documents": [0,5]}
                }
            }}
        },
        {"$match": {"$expr": {"$gte": ["$published","cutoff"]}}},
        {"$project": {"_id": 0, "title": 1, "published": 1}},
        {"$sort": {"published": -1}}
    ])

    return articles