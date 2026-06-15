#Graphs
#DFS
#BFS
#Stacks
#Queues
#Trees
class Library:
    def __init__(self,name,lib_name,books=None,members=None):
        self.name=name
        self.lib_name=lib_name
        if books is None:
            self.books=[]
        else:
            self.books=books
        if members is None:
            self.members=[]
        else:
            self.members=members
            #books and members are objects of Book and Member
    def returns(self,book,member):
        if member in self.members:
            if book in member.books:
                print("THANK YOU, you can now issue any other book")
                member.books.remove(book)
                book.qnty+=1 
            else:
                raise ValueError("You never borrowed it")
        else:
            raise ValueError("Not registered member")
    def register_book(self,book):
        for i in self.books:
            if book.bookid==i.bookid:
                raise ValueError("Already present")
        else:
            self.books.append(book)
            print(f"Book {book.name} registered")
    def issue_book(self,book,member):
        if member in self.members:
            if book in self.books and book.check():
                if book not in member.books:
                    book.qnty-=1
                    member.books.append(book)
                    print("Thank you enjoy reading")
                else:
                    raise ValueError("Book already issued")
            else:
                raise ValueError("Book not present")
        else:
            raise ValueError("Not a member")
    def register_member(self,member):
        for i in self.members:
            if member.regid==i.regid:
                raise ValueError("Already registered")
        else:
            self.members.append(member)
            print("You're now a registered member")
class Book:
    def __init__(self,name,bookid,author,qnty):
        self.name=name
        self.author=author
        self.bookid=bookid
        self.qnty=qnty
    def add_book(self,qnty):
        self.qnty+=qnty
    def check(self):
        return self.qnty>0
    def book_details(self):
        print("BOOK NAME: ",self.name)
        print("ISBN CODE: ",self.bookid)
        print("AUTHOR: ",self.author)      
class Member:
    def __init__(self,name,regid,email,books=None):
        self.name=name
        self.regid=regid
        self.email=email
        if books is None:
            self.books=[]
        else:
            self.books=books
