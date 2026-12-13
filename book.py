class Book:
    # 1. Define __init__(self, title, author, year, key, status="Want to Read"):
    def __init__ (self, title, author, year, key,status="Want to read"):
        self.title=title
        self.author=author
        self.year=year
        self.key=key
        self.status=status
    # 2. Define to_dict(self) -> dict:
    # Return a dictionary containing "title", "author", "year", "key", and "status"
    def to_dict(self):
        return{
            "title":self.title,
            "author":self.author,
            "year":self.year,
            "key":self.key,
            "status":self.status
        }
    # 3. Define __str__(self) -> str:
    # Return a readable string: f"[{self.status}] {self.title} by {self.author} ({self.year})"
    def __str__(self):
        return f"{self.title} by {self.author} in {self.year} and the status is {self.status}"

# book=Book("Dune","haris",2002,"88us","completed")
# print(book.to_dict())
# book.__str__()