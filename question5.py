# 5(i) Define a Python class named "Book" with attributes: title, author, and pages. Provide a method in the class to display information about the book.
#  Create an instance of the class and display the information. (10 marks)

# What is a Class?

# A class is like a blueprint for creating objects.
# It defines what properties (data) and actions (functions) an object will have.


# a class is a blueprint for creating objects.
# It allows you to bundle data (attributes) and behavior (methods) together in a structured way.
# Classes are central to object-oriented programming (OOP),
# which helps organize code into reusable and logical components.

# Definition: Declared using the class keyword.
# Attributes: Variables that hold data specific to the object.
# Methods: Functions defined inside the class that describe the behavior of the object.
# Objects (instances): Concrete realizations of the class, created using the class name.


# class Book:
# initializer
# sellf: It represents the current instance of the class.
# It allows each object to keep its own attributes separate.
# It’s how Python distinguishes between attributes of different object

class Book:
    # __init__() is called when the object is created.
    # self refers to the current object.
    # Without self, Python would not know which object's properties you want to access:
    def __init__(self, title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages

    # display() is a function (method)
    def display_infor(self):
        print('Title:', self.title)
        print('Author:',self.author)
        print('Pages',self.pages)

    # 5(iii) Create a function on the “Book” class that returns only the book title and its author (3 marks)
    # Add this method inside the Book class:

    def get_title_author(self):
        # Returns only the book title and author
        return f"{self.title} by {self.author}"
# create an object(instance) of the class Book

book1 = Book("Python Basics", "Winnie", 250)

# displays the information
book1.display_infor()


# 5(ii) Create a derived class "EBook" that inherits from the "Book" class. Add an additional attribute "format"
#  to the EBook class. Display information for an instance of the EBook class. (8 marks)
# Create an instance of the EBook class
class EBook(Book):
    def __init__(self, title, author, pages, format):
        super().__init__(title, author, pages) #super() calls the constructor of the parent class Book
        self.format = format  # format is the new attribute for EBook

    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)
        print("Format:", self.format)


# Create an EBook object
ebook1 = EBook("Learn Python", "Grace", 300, "PDF")

# Display EBook information
ebook1.display_info()



# 5(iii) Function to Return Only Title and Author
print("\n--- Title and Author ---")
print(book1.get_title_author())


# 5(iv) Definitions
# a) Class (2 marks)

# A class is a blueprint or template used to create objects. It defines the data and functions that the objects will have.

# b) Object (2 marks)

# An object is an instance of a class. It represents a real-world entity created from the class.