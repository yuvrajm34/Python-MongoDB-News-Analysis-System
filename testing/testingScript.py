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
    
def commonWordsVerification(filename, media_type):

    def extract_words(text):
        words = []
        current_word = []

        def is_word_char(char):
            return char.isascii() and (char.isalnum() or char in "-_")

        for char in text:
            if is_word_char(char):
                current_word.append(char.lower())
            elif current_word:
                words.append("".join(current_word))
                current_word = []

        if current_word:
            words.append("".join(current_word))

        return words

    word_count = {}
    chosen_media_type = media_type.lower()
    
    with open(filename, 'r') as file:
        for document in file:

            try:
                extracted_data = json.loads(document.strip())

                if extracted_data.get('media-type', '').lower() != chosen_media_type:
                    continue

                content = extracted_data.get('content', '')
                words = extract_words(content)

                for word in words:
                    if word in word_count.keys():
                        word_count[word] += 1
                    else:
                        word_count[word] = 1

            except json.JSONDecodeError as e:
                print(f"ERROR: {e}")

    sorted_words = sorted(word_count.items(), key=lambda item: item[1], reverse=True)

    if len(sorted_words) > 5:
        fifth_count = sorted_words[4][1]
        sorted_words = [item for item in sorted_words if item[1] >= fifth_count]

    print("=========================== TOP WORDS =============================")
    print(f"MEDIA TYPE: {media_type}\n")

    for word, count in sorted_words:
        print(f"{word}: {count}")

    if len(sorted_words) == 0:
        print("No articles found for that media type.")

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
    media_type1 = "news"
    media_type2 = "blog"

    # topSourcesVerification(filename)
    # recentArticlesPerSourceVerification(filename,"The Sydney News")
    # recentArticlesPerSourceVerification(filename,"Socio-Economics History Blog")
    # recentArticlesPerSourceVerification(filename,"Gossip Nigeria News.")
    # articleCountVerification(filename)
    commonWordsVerification(filename, media_type1)
    commonWordsVerification(filename, media_type2)

    

if __name__ == "__main__":
    main()