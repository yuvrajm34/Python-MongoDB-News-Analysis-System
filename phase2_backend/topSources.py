"""
topSources Method

Takes in the colleciton of documents to sort through.
Returns the top 5 news sources that published the most articles 
specifically in the year of 2015. Returns a set of source names and
the number of articles that were published.

"""
def topSources(db):

    """
        Match documents with the year of 2015.
        Group the documents by source and add all the totals for each.
        Sort be descending number of articles published.
        Perform window operations:
            - Sort by articles published again
            - Output documents with an additional field, the cutoff value
            which is assign based on the window of the first 5 documents
        Re-filter the documents but now compare the number of articles published to the cut off value.
            - Documents with a lesser number of articles published to the cut off value are the top 5 (including 
            ties in the 5th position)
        Project the correct fields.
        Resourt again just in case.
    """

    # result = db.articles.aggregate([
    #     {"$match" : {"published": {"$gte": "2015-01-01T00:00:00Z", "$lte": "2015-12-31T23:59:59Z"}}},
    #     {"$group" : {"_id": "$source", "articles_published": {"$sum": 1}}},
    #     {"$sort" : {"articles_published": -1}},
    #     {"$setWindowFields" : {
    #         "sortBy": {"articles_published": -1},
    #         "output": {
    #             "cutoff": {
    #                 "$last": "$articles_published",
    #                 "window": {"documents": [4,4]}
    #             }
    #         }
    #     }},
    #     {"$match": {"$expr": {"$gte": ["$articles_published", "$cutoff"]}}},
    #     {"$project": {"_id": 0, "source": "$_id", "articles_published": 1}},
    #     {"$sort": {"articles_published": -1}}
    # ])


    result = db.articles.aggregate([
        {"$match" : {"published": {"$gte": "2015-01-01T00:00:00Z", "$lte": "2015-12-31T23:59:59Z"}}},
        {"$group" : {"_id": "$source", "articles_published": {"$sum": 1}}},
        {"$sort" : {"articles_published": -1}},
        {"$setWindowFields" : {
            "sortBy": {"articles_published": -1},
            "output": {
                "rank": {"$rank": {}}
            }
        }},
        {"$match": {"rank": {"$lte": 5}}},
        {"$project": {"_id": 0, "source": "$_id", "articles_published": 1}},
        {"$sort": {"articles_published": -1}}
    ])


    final = []
    for entry in list(result):
        final.append({"source": entry["source"], "articles_published": entry["articles_published"]})
    
    # print(list(result))

    return final