# 1. Import search_books from api_client, and Book, ReadingList from storage.
from book import Book
from apiclient import search_books
from storage import ReadingList

def main():
    # 2. Instantiate reading_list = ReadingList()
    reading_list=ReadingList()
    # 3. Start a while True menu loop with 5 options:
    while (True):
        print("Welcome To the Library: ")
        print("Choose an Option: ")
        print("1. Search and Add Online Books")
        print("2. View the Reading list")
        print("3. Mark a Book Completed")
        print("4. Remove a Book")
        print("5. Quit")
        try:
            choice=int(input("Choose Between 1-5: "))
            #    1. Search online books (calls search_books, prints numbered results, lets user pick one to save)
            if choice==1:
                query=input("Enter the Name of the Book: ")
                limit=int(input("Enter the limits of the Books searched: "))
                book_list=search_books(query=query, limit=limit)
                if not book_list:
                    print("No Result Found")
                for i, item in enumerate(book_list, start=1):
                    print(f"{i} Book: {item["title"]}")
                    print(f"Author: {item["author"]}")
                    print(f"Year: {item["year"]}")
                    print("")
                try:
                    pick=int(input("Choose Book you want to add in the list: "))
                    if 1<=pick<=len(book_list):
                        book=Book(**book_list[pick-1])
                        if reading_list.add_book(book=book):
                            print("Saved!!!")
                        else:
                            print("Already in the List")
                    else:
                        print("Enter a valid Number")
                except ValueError:
                    print("Please enter a valid number")
            #    2. View my reading list (prints numbered saved books with status)
            elif choice==2:
                if not reading_list.books:
                    print("The List is empty")
                else:
                    for i, books in enumerate(reading_list.books, start=1):
                        print(f"{i} {books}")
            #    3. Mark a book as Completed
            elif choice==3:
                if not reading_list.books:
                    print("the List is empty")
                    continue
                for i, books in enumerate(reading_list.books, start=1):
                    print(f"{i} {books}")
                try:
                    print()
                    pick=int(input("Enter the Number you want to be Completed: "))
                    if reading_list.mark_completed(pick-1):
                        print("Mark as completed")
                    else:
                        print("Enter a valid number")
                except ValueError:
                    print("Please enter a valid number.")
            #    4. Remove a book from reading list
            elif choice==4:
                if not reading_list.books:
                    print("the List is empty")
                    continue
                for i, books in enumerate(reading_list.books, start=1):
                    print(f"{i} {books}")
                try:
                    print()
                    pick=int(input("Enter the Number you want to Remove: "))
                    if reading_list.remove_book(pick-1):
                        print("Remove")
                    else:
                        print("Enter a valid number")
                except ValueError:
                    print("Please enter a valid number.")
    
            #    5. Quit
            elif choice==5:
                print("Thanks For using the library Good Bye!!!!!")
                return
            else:
                print("Enter a valid Number")
        except ValueError:
            print("Please Enter a Valid Number")

if __name__ == "__main__":
    main()