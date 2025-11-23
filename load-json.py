import sys
import json
import pymongo
import time

"""
extractDocuments Method

Takes in the filename for the JSON file, while reading the lines of the file,
after a certain number of lines, yields a set of documents. This method is set
to yield batches of 5000 documents.

"""
def extractDocuments(filename):

    # Open the file, closes after done using.
    with open(filename, 'r') as file:
            batch = []

            # Loop through all lines in the file (representing each document).
            for document in file:
                try:
                    # Extract data, strip the string just in case there are spaces.
                    extracted_data = json.loads(document.strip())
                    batch.append(extracted_data)
                
                except json.JSONDecodeError as e:
                    print(f"ERROR: {e}")


                # Yield a batch every 5000 lines/documents.
                if(len(batch) >= 5000):
                    yield batch
                    batch = []
            
            # Yield any leftovers.
            if batch:
                yield batch

def main(filename, mongoPort):
    
    startTime = time.time()
    # Command line input allocation.

    try: mongoPort = int(mongoPort)
    except: 
        print("Invalid port value. Port must be an integer value.")
        return

    print("===================================================================")
    print("Starting Extraction...")
    print(f"JSON Filename: {filename}")
    print(f"Port Found: {str(mongoPort)}")
    print("\n...Extracting...\n")
    client = pymongo.MongoClient('localhost', int(mongoPort))
    
    # Access the database if it exists or create one if it doesnt.
    db = client["291db"]

    # Check to see if the collection "articles" exists, then drop. 
    if "articles" in db.list_collection_names():
        collection = db["articles"]
        collection.drop()

    # Create new collection regardless.
    collection = db["articles"]

    batchCount = 0
    documentCount = 0

    # Go through all returned batches and insert them into the collection.
    for batch in extractDocuments(filename):
        collection.insert_many(batch)
        batchCount += 1
        documentCount += len(batch)
    
    print(f"\nExtraction complete, operation completed in {time.time() - startTime:.4f} seconds")
    print(f"Extracted data in {str(batchCount)} batches.")
    print(f"Documents inserted into collection: {str(documentCount)}")
    print("===================================================================")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise Exception("Invalid arguments. Must be in the form 'python3 load-json.py <json> <port>'")
    
    filename = sys.argv[1]
    mongoPort = sys.argv[2]
    main(filename, mongoPort)