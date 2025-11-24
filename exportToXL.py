import json
from openpyxl import Workbook

def main():
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "JSON DATA"
    sheet["A1"] = "ID"
    sheet["B1"] = "Content" 
    sheet["C1"] = "Title"
    sheet["D1"] = "Media Type"
    sheet["E1"] = "Source"
    sheet["F1"] = "Published Date" 

    row = 2
    filename = "chunk_1.json"
    with open(filename, 'r') as file:
        for document in file:
            
            try: 
                extracted_data = json.loads(document.strip())
                sheet["A"+str(row)] = extracted_data["id"]
                sheet["B"+str(row)] = extracted_data["content"]
                sheet["C"+str(row)] = extracted_data["title"]
                sheet["D"+str(row)] = extracted_data["media-type"]
                sheet["E"+str(row)] = extracted_data["source"]
                sheet["F"+str(row)] = extracted_data["published"]
                row += 1
            except json.JSONDecodeError as e: print(f"ERROR: {e}")


    workbook.save(filename="Chunk1Data.xlsx")
    

if __name__ == "__main__":
    main()