class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author

class IssuedBook(Book):
    def __init__(self, title, author,issuedays):
        super().__init__(title, author)
        self.issuedays=issuedays
       

    def fine_amnt(self):
        if self.issuedays>14:
            due_days=self.issuedays-14
            print("the fine is",due_days*5)

book_instance=IssuedBook("datascince","jack",20)
book_instance.fine_amnt()
          
