import json

def topSourcesVerification(filename):
    
    source_count = {}

    with open(filename, 'r') as file:
        for document in file:
            
            try: 
                extracted_data = json.loads(document.strip())
                sourceName = extracted_data['source']
            
                if(sourceName in source_count.keys()): source_count[sourceName] += 1
                else: source_count[sourceName] = 1

            except json.JSONDecodeError as e: print(f"ERROR: {e}")

    # sourceCountOrdered = {k: v for k, v in sorted(source_count.items(), key=lambda item: item[1], reverse=True)}
    top5 = dict(list(sorted(source_count.items(), key=lambda item: item[1], reverse=True))[:5])
    print("=========================== TOP 5 SOURCES =========================")
    for key in top5.keys():
        print(f"{key}: {top5[key]}")
    print("===================================================================\n")


def recentArticlesPerSourceVerification(filename,source):

    articles = []
     
    with open(filename, 'r') as file:
        for document in file:
            
            try: 
                extracted_data = json.loads(document.strip())
                if extracted_data['source'] == source: articles.append(extracted_data)

            except json.JSONDecodeError as e: print(f"ERROR: {e}")

    sortedArticles = sorted(articles, key=lambda article: article["published"].lower(), reverse=True)

    print("====================== TOP 5 RECENT ARTICLES ======================")
    print(f"SOURCE: {source}\n")
    for i in range(0,5 if len(sortedArticles) > 5 else len(sortedArticles)):
        print(sortedArticles[i]["title"] + " | " + sortedArticles[i]["published"])
    print("===================================================================\n")
    
def articleCountVerification(filename):
    articles = []
    with open(filename, 'r') as file:
        for document in file:
            
            try: 
                extracted_data = json.loads(document.strip())
                articles.append(extracted_data)

            except json.JSONDecodeError as e: print(f"ERROR: {e}")
    
    print("====================== TESTING ARTICLE COUNT ======================")
    date = "d"
    while date != "":
        date = input("Enter date: ")
        count_news = 0
        count_blog = 0
        for a in articles:
            if date in a["published"]:
                if a["media-type"].lower() == "news":
                    count_news += 1
                elif a["media-type"].lower() == "blog":
                    count_blog += 1
        print(f"News count: {count_news}, blog count: {count_blog}")
                
    print("===================================================================\n")
    print(articles)
    


def main():
    filename = "chunk_1.json"

    # topSourcesVerification(filename)
    # recentArticlesPerSourceVerification(filename,"The Sydney News")
    # recentArticlesPerSourceVerification(filename,"Socio-Economics History Blog")
    # recentArticlesPerSourceVerification(filename,"Gossip Nigeria News.")
    articleCountVerification(filename)

    

if __name__ == "__main__":
    main()