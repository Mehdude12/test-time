class Book:
    def ___init__(self, author, title):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        self.is_borrowed = True
        print(f"You hav now issued the book {self.title}")

    def return_book(self):
        self.is_borrowed = False
        print(f"You have now returned {self.title}")

    def availible(self):
        if self.is_borrowed == False:
            print("Not availible")
        else:
            print("Availible")


Sherlock_Holmes = Book("i", "l")
Harry_potter = Book("i", "l")
Percy_Jackson = Book("i", "l")
Harry_potter.borrow()
Sherlock_Holmes.borrow()
Harry_potter.return_book()
for i in list(Harry_potter, Sherlock_Holmes, Percy_Jackson):
    i.availible()
