# NAME: library.py

# IMPORT STATEMENTS
# No additional modules are needed. 

# CLASS DEFINITIONS
# Create a class named book
class Book:
# Define the initialization method that accepts title and author 
  def __init__(self, title, author):
# Store the title using self.title
    self.title = title
# Store the author using self.author
    self.author = author
# Set self.is_available to True by default.
    self.is_available = True

# Define the string representation method
  def __str__(self):
  
# Check if the book is available
    if self.is_available:
# If available, set the status to Available
      status = "Available"
# Otherwise, set the status to Checked Out
    else:
      status = "Checked Out"
      
# Return the book's title, author, and availability
    return f"{self.title} by {self.author} - {status}"
# Define the checkout method
    def checkout(self):
# Set self.is_available to False
        self.is_available = False

    # Define the return_book method
    def return_book(self):
        # Set self.is_available to True
        self.is_available = True

# PROGRAM LOGIC
# Create the 1st book object with a title and author
book1 = Book("Think Python", "Allen Downey")

# Create the 2nd book object with a title and author
book2 = Book("The Hobbit", "J.R.R. Tolkien")

# Display the initial library status heading 
print("--- Library Status ---")
# Print the status of both books
print(book1)
print(book2)

# Display a message indicating which book is being checked out 
print("\nChecking out 'The Hobbit'...")

# Call the checkout method for the second book
book2.checkout()
# Display the updated library status heading
print("\n--- Updated Status ---")
# Print the updated status of both books
print(book1)
print(book2)
