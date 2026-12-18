# IMPORT STATEMENTS
# No additional modules are needed 

# FUNCTION DEFINITIONS
# Add Expense Function
def add_expense(expenses):
  # Ask the user to enter a categorey 
  category = input("Enter Category: ")
  # Ask the user to enter a vendor
  vendor = input("Enter Vendor: ")
# Ask the user to enter a valid amount
  while True:
    try:
      amount = float(input("Enter amount: "))
      break
    except ValueError:
      print("Invalid amount. Please enter a number.")
  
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

# Total expense Function
def total_expenses(expenses):
  # Initialize the total to zero
  total = 0
  # Loop through all expenses in the list and add each expense amount 
  for expense in expenses:
    total += expense["amount"]
  # Give the user the total 
  return total

# Category Total Function
def category_total(expenses, category):
  # Set initial total to zero
  total = 0
  for expense in expenses:
    if expense["category"].lower() == category.lower():
      total += expense["amount"]
  return total
  
# Vendor total function
def vendor_total(expenses, vendor):
  # Set inital total to zero
  total = 0
  # Loop through all expenses in the list
  for expense in expenses:
    # Check if the expense vendor matches
    if expense["vendor"].lower() == vendor.lower():
      total += expense["amount"]
  return total

    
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
  # If the user selects 2, display the totaling options
  elif selection == "2":
    # Display the 3 totaling options
    print("\n--- Totaling Options ---")
    print("A: All Expenses")
    print("C: Filter by Category")
    print("V: Filter by Vendor")
    # Ask the user to choose an option
    choice = input("Choice: ").upper()
    # If A is selected, calculate all expenses
    if choice == "A":
      total = total_expenses(expenses)
      print(f"The total for all expenses is ${total:.2f}")
    # If C is selected, calculate the category total
    elif choice == "C":
      category = input("Enter Category to sum: ")
      total = category_total(expenses, category)
      print(f"The total for {category} is: ${total:.2f}")
    # If V is selected, calculate the vendor total
    elif choice == "V":
      vendor = input("Enter Vendor to sum: ")
      total = vendor_total(expenses, vendor)
      print(f"The total for {vendor} is: ${total:.2f}")
   # Otherwise show an invalid choice message
    else:
      print("Invalid choice. Please try again.")
    
  # If the user selects 3, exit the program 
  elif selection == "3":
    print("Thank you for using the Expense Tracker!")
    # Exit the loop
    break
  # Otherwise, display an invalid selection message
  else:
    print("Invalid selection. Please try again.")
