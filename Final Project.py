# IMPORT STATEMENTS
# No additional modules are needed 

# FUNCTION DEFINITIONS
# Add Expense Function
def add_expense(expenses):
  # Ask the user to enter a categorey 
  category = input("Enter Category: ")
  # Ask the user to enter a vendor
  vendor = input("Enter Vendor: ")
  # Ask the user to enter an amount
  amount = float(input("Enter Amount: "))
  # Ask user to enter a date
  date = input("Enter Date: ")
  # Store the information in a dictionary
  expense = { 
    "category": category,
    "vendor": vendor,
    "amount": amount,
    "date": date
  }
  # Append the dictionary to the expenses list
  expenses.append(expense)
  # confirm that the expense was added
  print("Expense added successfully!")



# PROGRAM LOGIC
# Create an empty list to store expense dictionaries
expenses = []
# Start a loop that continuously displays the main menu
while True:
  # Display the three menu options
  print("\n--- Expense Tracker ---")
  print("1. Add New Expense")
  print("2. Get Totals")
  print("3. Exit")
  # Ask user to enter a selection
  selection = input("Selection: ")
  # If the user selects 1, call the add expense function
  if selection == "1":
    add_expense(expenses)
  # If the user selects 2, display the expenses
  elif selection == "2":
    print(expenses)
  # If the user selects 3, exit the program 
  elif selection == "3":
    print("Thank you for using the Expense Tracker!")
    # Exit the loop
    break
  # Otherwise, display an invalid selection message
  else:
    print("Invalid selection. Please try again.")
