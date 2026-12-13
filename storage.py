import json
from book import Book 
from pathlib import Path


class ReadingList:
    # 1. Define __init__(self, filename="reading_list.json"):
    #    - Store self.filepath = Path(filename)
    #    - Create an empty list self.books = []
    #    - Call self.load() so existing books load automatically on startup
    def __init__(self, filename="reading_list.json"):
        self.filepath=Path(filename)
        self.books=[]
        self.load()

    # 2. Define load(self):
    #    - Check if self.filepath.exists() is True; if not, return early
    #    - Open self.filepath in read mode ("r", encoding="utf-8") inside a try/except json.JSONDecodeError block
    #    - Load the raw list of dicts using json.load(file)
    #    - Loop through each dict and append Book(**item) into self.books
    def load(self):
        if not self.filepath.exists():
            return
        try:
            with open(self.filepath,"r") as f:
                data=json.load(f)
                for item in data:
                    self.books.append(Book(**item))
        except Exception as e:
            print(e)
    # 3. Define save(self):
    #    - Convert every Book in self.books into a dict using a list comprehension: [b.to_dict() for b in self.books]
    #    - Open self.filepath in write mode ("w", encoding="utf-8") and write with json.dump(data, file, indent=4)
    def save(self):
        data = [book.to_dict() for book in self.books]
        try:
            with open(self.filepath, "w") as f:
                json.dump(data,f,indent=4)
        except Exception as e:
            print(e)
    # 4. Define add_book(self, book: Book) -> bool:
    #    - Loop through self.books; if any existing book has the same key (b.key == book.key), return False
    #    - Otherwise append book to self.books, call self.save(), and return True
    def add_book(self, book:Book):
        for b in self.books:
            if b.key==book.key:
                return False
        self.books.append(book)
        self.save()
        return True
    # 5. Define mark_completed(self, index: int) -> bool:
    #    - Check if 0 <= index < len(self.books); if valid, set self.books[index].status = "Completed", call self.save(), and return True
    #    - Otherwise return False
    def mark_completed(self, index:int):
        if 0<=index<len(self.books):
            self.books[index].status="Completed"
            self.save()
            return True
        else:
            return False
    # 6. Define remove_book(self, index: int) -> bool:
    #    - Check if 0 <= index < len(self.books); if valid, pop the book at index, call self.save(), and return True
    #    - Otherwise return False
    def remove_book(self,index:int):
        if 0<=index<len(self.books):
            self.books.pop(index)
            self.save()
            return True
        else:
            return False
# read=ReadingList()
# if not read.books:
#     print("The List is empty")
# else:
#     for i, books in enumerate(read.books, start=1):
#         print(f"{i} {books}")