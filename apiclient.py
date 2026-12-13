import requests
base_url="https://openlibrary.org/search.json"
# 1. Define a function 'search_books(query: str, limit: int = 5) -> list[dict]':
#    - Base URL is "https://openlibrary.org/search.json"
#    - Create a params dictionary with "q": query and "limit": limit
def search_books(query:str, limit:int=5):
    params={"q": query, "limit":limit}
    headers = {"User-Agent": "MyBookApp/1.0 (itsharis921@gmail.com)"}
    # 2. Wrap the HTTP call in a try/except block to catch requests.exceptions.RequestException:
    #    - Send a GET request with params and timeout=10
    #    - Check response.status_code; if it is not 200, print the status code and return an empty list []
    try:
    # 3. Parse the JSON using response.json() and extract the "docs" list (default to [] if missing).
        response=requests.get(base_url,params=params,headers=headers, timeout=10)
        if response.status_code!=200:
            print("Api Calling Error")
            return[]
        data=response.json()
        raw_books=data.get("docs",[])
        results=[]
        for item in raw_books:
            title=item.get("title","unknown title")
            year=item.get("first_publish_year", "N/A")
            key=item.get("key","Unknown")
            authors=item.get("author_name")or["Unknown"]
            author=authors[0]
        # 4. Loop through each raw book dict in "docs" and build a clean dictionary with:
        #    - "title": book.get("title", "Unknown Title")
        #    - "author": book.get("author_name", ["Unknown Author"])[0]
        #    - "year": book.get("first_publish_year", "N/A")
        #    - "key": book.get("key", "")
            results.append({
                "title":title,
                "year":year,
                "author": author,
                "key": key
            })
        # 5. Return the list of cleaned book dictionaries.
        return results

    except Exception as e:
        print(e)
        return[]
# i=1
# search=search_books("Gjhsj", 5)
# for item in search:
#     print(f"{i} Book: {item["title"]}")
#     print(f"Author: {item["author"]}")
#     print(f"Year: {item["year"]}")
#     print("")
#     i+=1
    






