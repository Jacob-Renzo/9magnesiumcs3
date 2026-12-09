
class Publication:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author

    def display_info(self):
        print("Title:", self.__title)
        print("Author:", self.__author)


class Book(Publication):
    def __init__(self, title, author, number_of_pages):
        super().__init__(title, author)

        if number_of_pages > 0:
            self.__number_of_pages = number_of_pages
        else:
            print("The number of pages must be positive.")
            self.__number_of_pages = 0

    def display_info(self):
        super().display_info()
        print("Number of Pages:", self.__number_of_pages)


class Magazine(Publication):
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)

        if issue_number > 0:
            self.__issue_number = issue_number
        else:
            print("The issue number must be positive.")
            self.__issue_number = 0

    def display_info(self):
        super().display_info()
        print("Issue Number:", self.__issue_number)


#creates2Publication objects
pub1 = Publication("General Science", "John Smith")
pub2 = Publication("For 2 noh", "Jacob Renzo")

#creates 2 Book objects
book1 = Book("Harry Potter", "J.K. Rowling", 350)
book2 = Book("The Little Prince", "Antoine de Saint-Exupery", 96)

#creates 2 Magazine objects
mag1 = Magazine("National Geographic", "Susan Goldberg", 12)
mag2 = Magazine("Vogue", "Phil Bausa", 25)


#displays information
print("PUBLICATIONS")
pub1.display_info()
print()
pub2.display_info()

print("\nBOOKS")
book1.display_info()
print()
book2.display_info()

print("\nMAGAZINES")
mag1.display_info()
print()
mag2.display_info()
