import requests

# 1. Define a function 'search_books(query: str, limit: int = 5) -> list[dict]':
#    - Base URL is "https://openlibrary.org/search.json"
#    - Create a params dictionary with "q": query and "limit": limit

# 2. Wrap the HTTP call in a try/except block to catch requests.exceptions.RequestException:
#    - Send a GET request with params and timeout=10
#    - Check response.status_code; if it is not 200, print the status code and return an empty list []

# 3. Parse the JSON using response.json() and extract the "docs" list (default to [] if missing).

# 4. Loop through each raw book dict in "docs" and build a clean dictionary with:
#    - "title": book.get("title", "Unknown Title")
#    - "author": book.get("author_name", ["Unknown Author"])[0]
#    - "year": book.get("first_publish_year", "N/A")
#    - "key": book.get("key", "")

# 5. Return the list of cleaned book dictionaries.