import json
import logging
from datetime import datetime
class book:
    book_id:int
    title:str
    author:str
    total_copies:int
    available_copies:int
    issue_date:str

    def __init__(self, book_id, title, author, total_copies, available_copies, issue_date):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.total_copies=total_copies
        self.available_copies=available_copies
        self.issue_date=issue_date

class person:
    name: str
    id: str
    def __init__(self, name, id):
        self.name=name
        self.id=id

class member(person):
    borrowed_book: list[book]
    fine_amount: int
    def __init__(self,name, id, fine_amount, borrowed_book, issue_date):
        super().__init__(name, id,issue_date)
        self.fine_amount=0
        self.borrowed_book=[]

    def borrow_book(self, book_id):
        self.borrowed_books.append({
            "book_id": book_id,
            "issue_date": datetime.now().strftime("%Y-%m-%d")
        })
    
    def cal_fine(self, current_day):
        due_days = 7
        fine_per_day = 10
        total_fine = 0

        for book in self.borrowed_books:
            days_borrowed = current_day - book["issue_day"]

            if days_borrowed > due_days:
                late_days = days_borrowed - due_days
                total_fine += late_days * fine_per_day

        self.fine_amount = total_fine
        return total_fine

        
        
class library:    
    list_of_book:list[book]
    list_of_member:list[member]

    def __init__(self, list_of_book,  list_of_member):
        self.list_of_book=list_of_book
        self.list_of_member=list_of_member

    def add_book(self,filename="books_data.json"):
        for i in range(2):
            book_id=input("enter the book id :")
            book_title=input("enter the book title : ")
            author=input("enter the author name : ")
            total_copies=input("enter the total copies : ")
            available_copies=input("enter the available copies : ")
            issue_date=input("enter the issue date : ")
            book_detail={
                "book_id":book_id,
                "book_title":book_title,
                "author":author,
                "total_copies":total_copies,
                "available_copies":available_copies,
                "issue_date":issue_date
                }
            self.list_of_book.append(book_detail)
            with open(filename, "w") as f:
                json.dump(self.list_of_book, f, indent=4)
                logging.info("add book detail successfully")


    def register_member(self, filename="members_data.json"):
        for i in range(2):
            name=input("enter the name of member :")
            id=input("enter the meber id : ")
            fine=input("enter the fine of member : ")
            borrow_book=input("enter the borrow book : ")
            member_detail={
                "name":name,
                "id":id,
                "fine":fine,
                "borrow_book":borrow_book,
            }
            self.list_of_member.append(member_detail)

            with open (filename, "w") as f:
                json.dump(self.list_of_member, f, indent=4)
                logging.info("member registered successfully")

    def issue_book(self, id, filename="books_data.json", ):
        try:
            with open(filename, "r") as f:
                data=json.load(f)
                found=False
            for item in data:
                if item["book_id"]==id:
                    if item["avaiable_book"]>0:
                        item["avaiable_book"]-=1
                        found=True
                    else:
                        logging.warning("no book available")
            if not found:
                logging.error("book not found ")

            with open(filename, "w") as f:
                json.dump(data, f, indent=4)
                logging.info("book issue successfully")
        except Exception as e:
            logging.error(f"file not found {e}")
        
    def return_book(self,id,  filename="books_data.json"):
        try:
            with open(filename, "r") as f:
                data=json.load(f)
                found=False
            for item in data:
                if item["book_id"]==id:
                    item["available_copies"]+=1
                    found=True  
            if not found:
                logging.warning("book not match")

            with open(filename, "w") as f:
                json.dump(data, f, indent=4)
                logging.info("book return successfully")
        except Exception as e:
            logging.error(f"file not found {e}")

logging.basciConfig(
    fiiename="degubbuging_p2_file.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.DEBUG
)


