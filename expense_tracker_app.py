import csv
import datetime
import time

class ExpenseTracker:
    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.expenses = [] # Multi-Dimensional List to store expenses (list inside a list)
        self.categories = ["Business", "Cash", "Childcare", "Eating out & takeaway", "Education", 
                           "Entertainment", "Fees & Interest", "Gifts & donations", "Groceries", "Health & medical", 
                           "Home", "Home loan", "Insurance", "Other investments", "Personal care", "Pets",
                           "Professional services", "Shares", "Shopping", "Sports & fitness", "Tax paid",
                           "Transfers & payments", "Travel & holidays", "Utilities", "Vehicle & transport", "Other"]
        
        # Determine max category length for formatting report
        self.max_category_length = 15 #set default max length for category display on report
        if self.categories:
            self.max_category_length = max(len(category) for category in self.categories)
            if self.max_category_length < 15:
                self.max_category_length = 15
                
        self.load_expenses() #Load data from CSV file if exists

    def load_expenses(self):
        """
        Load expense data from CSV file to self.expenses
        """
        print(f"\nTry to load data from {self.filename}...")
        time.sleep(1) #Simulate loading time
        try:
            with open(self.filename, mode="r", newline='', encoding='utf-8') as f:
                
                # CSV module for read data
                reader = csv.reader(f)
                
                for row in reader:
                    if row: #If the row is not empty
                        # Extract data from each row
                        date = row[0]
                        category = row[1]
                        description = row[2]
                        
                        # Change string to float for amount
                        amount = float(row[3]) 
                        
                        # input data (as a list) into our main list
                        self.expenses.append([date, category, description, amount])
                
                print(f"Data Loaded Successfully! Total {len(self.expenses)} transaction.")

        except FileNotFoundError:
            print(f"File {self.filename} not found!")
        
        except Exception as e:
            # Handle other exceptions
            print(f"Error: {e}")

    def save_expenses(self):
        """
        Save data from self.expenses to file CSV
        """
        print(f"Try to save data to {self.filename}...")
        time.sleep(1) #Simulate saving time
        try:
            with open(self.filename, mode="w", newline='', encoding='utf-8') as f:
                writer = csv.writer(f)

                for expense in self.expenses:
                    writer.writerow(expense)

            print(f"Data Saved Successfully. Total {len(self.expenses)} transaction.")
        except Exception as e:
            print(f"Error while saving data to CSV file: {e}")

    def main_menu(self):
        """
        Show main menu and handle user input, main menu options:
        1. Add New Transaction --> to add new expense to self.expenses.
        2. See All Transactions --> to view all expenses in self.expenses.
        3. Remove Transaction --> to remove an expense from self.expenses.
        4. Show Report --> to generate report from self.expenses.
        5. Save & Exit --> to save data to CSV and exit the program.
        """
        while True:
            print("\n--- Student Expense Tracker ---")
            print("1. Add New Transaction")
            print("2. See All Transactions")
            print("3. Update Transaction")
            print("4. Remove Transaction")
            print("5. Show Report")
            print("6. Save & Exit")
            
            # Get user input for menu choice
            choice = input("Input the Menu (1-6): ")
            
            # Menu options handling
            if choice == '1':
                self.add_expense() 
            elif choice == '2':
                self.view_expenses()
            elif choice == '3':
                self.update_expense()
            elif choice == '4':
                self.delete_expense()
            elif choice == '5':
                self.generate_report()
            elif choice == '6':
                self.save_expenses()
                print("Exiting the program...")
                break
            else:
                print("Input not valid!. Please choose a number between 1-6.")

    def add_expense(self):
        """
        add new expense to self.expenses with input validation
        - Date: automatically filled with today's date in YYYY-MM-DD format
        - Category: choose from predefined categories with validation
        - Description: string input with max 150 characters
        - Amount: float input with validation (non-negative)
        """
        print("\n--- Adding New Expenses ---")

        # Get today date as default (automatically filled)
        date = datetime.date.today().strftime("%Y-%m-%d") #date in YYYY-MM-DD format
        print(f"Today Date: {date}")

        # Date Transaction  Validation (Optional: allow user to input custom transaction date)
        while True:
            # Ask user if they want to input custom date
            custom_date_choice = input("Do you want to input a custom transaction date? (y/n): ").lower()
            
            if custom_date_choice == 'y':
                custom_date_input = input (f"Enter Transaction Date (YYYY-MM-DD) [default is today {date}]: ")
                
                if not custom_date_input:
                    print(f"Using today's date: {date}")
                    break #If user input is empty, use today's date
                try:
                    # Try to parse the input date
                    parsed_date = datetime.datetime.strptime(custom_date_input, "%Y-%m-%d").date()

                    if parsed_date > datetime.date.today():
                        print("Date cannot be in the future! Please try again.")
                    else:
                        date = parsed_date.strftime("%Y-%m-%d")
                        print(f"Transaction date set to: {date}")
                        break
                except ValueError:
                    print("Invalid date format! Please enter date in YYYY-MM-DD format.")
            elif custom_date_choice == 'n':
                print(f"Using today's date: {date}")
                break
            else:
                print("Invalid choice! Please enter 'y' or 'n'.")
    
        # Category Validation
        print("Choose Category from the list below:")
        for i, category_name in enumerate(self.categories, start=1):
            print(f"{i}. {category_name}")
        
        # Request input user by choosing number from the category list + validation
        while True:
            try:
                user_choice = int(input(f"Enter the number corresponding to the category (1-{len(self.categories)}): "))
                if 1 <= user_choice <= len(self.categories):
                    category = self.categories[user_choice - 1]
                    break
                else:
                    print("Not Valid! Please try again choose a valid number from the list.")
            except ValueError:
                print("Value Error! Please enter a number.")

        # Description Input and Validation
        while True:
            description = input("Enter Description if any (max 150 characters): ")

            if len(description) > 150:
                print("Description too long! Please limit to 150 characters.")
            else:
                break
        
        # Amount Input with Validation
        while True:
            try:
                amount = float(input("Enter Amount (e.g., 123.45): "))
                if amount < 0:
                    print("Amount cannot be negative! Please enter a valid amount.")
                else:
                    break
            except ValueError:
                print("Invalid input! Please enter a numeric value for the amount.")
        
        # Add the new expense to the expenses list
        self.expenses.append([date, category, description, amount])
        print(f"New expense added successfully!\n[{date}, {category}, {description}, ${amount:.2f}]")
    
    def view_expenses(self):
        """
        View all transactions (expenses) in self.expenses in a formatted table
        """
        print("\n--- All Transactions ---")
        if not self.expenses: #Check if expenses list is empty same as len(self.expenses) == 0
            print("No transactions found.")
            return


        # Print table header
        print(f"{'No.':<5} | {'Transaction Date':<12} | {'Category':<{self.max_category_length}} | {'Description':<50} | {'Amount ($)':>10}")
        print("=" * 115)

        # Loop through expenses and print each in formatted way
        for i, expense in enumerate(self.expenses, start=1):
            # Get data from each expense
            date = expense[0]
            category = expense[1]
            description = expense[2]
            amount = expense[3]

        # cut description if too long
            if len(description) > 47:
                description = description[:47] + "..."

            # Print formatted expense data
            print(f"{i:<5} | {date:<16} | {category:<{self.max_category_length}} | {description:<50} | ${amount:>10.2f}")

        total_all_expenses = sum(expense[3] for expense in self.expenses)
        print(f"\nTotal All Expenses: ${total_all_expenses:.2f}")

    def delete_expense(self):
        """
        Remove an expense from self.expenses by its index
        """
        print("\n--- Remove Transaction ---")

        # Show all expenses first
        self.view_expenses()

        if not self.expenses:
            return #If no expenses, exit the function. Return to main menu
        
        # Get user input for which expense to delete
        while True:
            try:
                choice = int(input("Enter the transaction number to remove (0 to cancel): "))

                # Cancel if user inputs 0
                if choice == 0:
                    print("Transaction removal cancelled.")
                    return #Exit the function, return to main menu
                if 1 <= choice <= len(self.expenses):
                    removed_expense_index = choice - 1

                    #Last confirmation before deletion
                    confirm = input(f"Are you sure you want to remove transaction No.{choice}? (y/n): ").lower()
                    if confirm == 'y':
                        removed_expense = self.expenses.pop(removed_expense_index)
                        print(f"Transaction No.{choice} removed successfully: {removed_expense}")
                        return
                    else:
                        print("Transaction removal cancelled.")
                        return
                else:
                    print(f"Invalid choice! Please enter a valid transaction number between 1 and {len(self.expenses)}.")
                
            except ValueError:
                print("Value Error! Please enter a numeric value.")

    def generate_report(self):
        """
        Generate a simple report of total expenses per category
        """
        print("\n--- Expense Report ---")
        
        # Check if there are expenses to report
        if not self.expenses:
            print("No transactions found to generate report.")
            return

        # Dictionary to hold total amount per category
        report_data = {}

        # Calculate total amount per category [date, category, description, amount]
        for expense in self.expenses:
            category = expense[1]
            amount = expense[3]

            if category in report_data:
                report_data[category] += amount
            else:
                report_data[category] = amount

        # Print the report header
        print("\n--- Total Expenses by Category ---")

        # set maximum bar length
        max_bar_length = 50

        # set $100/'#' scale 
        hash_scale = 100.0

        # Sort dictionary by amount in descending order and print each category with total amount and bar graph
        sorted_report = sorted(report_data.items(), key=lambda item: item[1], reverse=True)

        #Loop through sorted report data and print
        for category, total_amount in sorted_report:
            # Calculate number of hashes for the bar graph
            num_hashes = int((total_amount / hash_scale))
            bar_graph = ""

            if num_hashes > max_bar_length:
                bar_graph = '#' * max_bar_length + " (exceeds max scale)"
            elif num_hashes == 0 and total_amount > 0:
                bar_graph = f"# (less than ${hash_scale})"
            else:
                bar_graph = '#' * num_hashes
            
            # Print formatted report line
            print(f"{category:<{self.max_category_length}} | ${total_amount:>10.2f} | {bar_graph}")

        total_all_expenses = sum(expense[3] for expense in self.expenses)
        print(f"\nTotal All Expenses: ${total_all_expenses:.2f}")

    def update_expense(self):
        """
        Update an existing expense in self.expenses by its index
        """
        print("\n--- Update Transaction ---")

        # Show all expenses first
        self.view_expenses()
        if not self.expenses:
            return #If no expenses, exit the function. Return to main menu
        
        # Get user input for which expense to update
        while True:
            try:
                choice = int(input("Enter the transaction number to update (0 to cancel): "))
                # Cancel if user inputs 0
                if choice == 0:
                    print("Transaction update cancelled.")
                    return #return to main menu
                if 1 <= choice <= len(self.expenses):
                    update_expense_index = choice - 1
                    expense_to_update = self.expenses[update_expense_index]
                    print(f"Selected Transaction No.{choice} for update: {expense_to_update}")
                    break
                else:
                    print(f"Invalid choice! Please enter a valid transaction number between 1 and {len(self.expenses)}.")
            except ValueError:
                print("Value Error! Please enter a numeric value.")

        print("\n --- Update Transaction Fields ---")
        while True:
            # Sub-menu for updating fields
            print("\nWhich field do you want to update?")
            print(f"1. Date [Current Date: {expense_to_update[0]}]")
            print(f"2. Category [Current Category: {expense_to_update[1]}]")
            print(f"3. Description [Current Description: {expense_to_update[2]}]")
            print(f"4. Amount [Current Amount: ${expense_to_update[3]:.2f}]")
            print("5. Finish Update & Save Changes")
            sub_menu_choice = input("Enter your choice (1-5): ")

            # Update Date
            if sub_menu_choice == '1':
                while True:
                    new_date_input = input("Enter new Transaction Date (YYYY-MM-DD): ")
                    if not new_date_input:
                        print("Date cannot be empty! Please try again.")
                        continue
                    try:
                        parsed_date = datetime.datetime.strptime(new_date_input, "%Y-%m-%d").date()
                        if parsed_date > datetime.date.today():
                            print("Date cannot be in the future! Please try again.")
                        else:
                            expense_to_update[0] = parsed_date.strftime("%Y-%m-%d")
                            print("Date updated successfully.")
                            break
                    except ValueError:
                        print("Invalid date format! Please enter date in YYYY-MM-DD format.")
            
            # Update Category
            elif sub_menu_choice == '2':
                print("Choose new Category from the list below:")
                for i, category_name in enumerate(self.categories, start=1):
                    print(f"{i}. {category_name}")
                while True:
                    try:
                        user_choice = int(input(f"Enter the number corresponding to the category (1-{len(self.categories)}): "))
                        if 1 <= user_choice <= len(self.categories):
                            expense_to_update[1] = self.categories[user_choice - 1]
                            print("Category updated successfully.")
                            break
                        else:
                            print("Not Valid! Please try again choose a valid number from the list.")
                    except ValueError:
                        print("Value Error! Please enter a number.")
            
            # Update Description
            elif sub_menu_choice == '3':
                while True:
                    new_description = input("Enter new Description (max 150 characters): ")
                    if len(new_description) > 150:
                        print("Description too long! Please limit to 150 characters.")
                    else:
                        expense_to_update[2] = new_description
                        print("Description updated successfully.")
                        break
            
            #update Amount
            elif sub_menu_choice == '4':
                while True:
                    try:
                        new_amount = float(input("Enter new Amount (e.g., 123.45): "))
                        if new_amount < 0:
                            print("Amount cannot be negative! Please enter a valid amount.")
                        else:
                            expense_to_update[3] = new_amount
                            print(f"Amount updated successfully to ${new_amount:.2f}.")
                            break
                    except ValueError:
                        print("Invalid input! Please enter a numeric value for the amount.")

            # Finish Update & Save Changes
            elif sub_menu_choice == '5':
                print(f"Transaction No.{choice} updated successfully.")
                break
            else:
                print("Input not valid!. Please choose a number between 1-5.")



#=======================Main Program==========================
if __name__ == "__main__":
    print("Welcome to the MyExpenses: Every Cent Counts! Application")
    my_expense_tracker = ExpenseTracker()
    my_expense_tracker.main_menu()
    print("Thank you for using the MyExpenses: Every Cent Counts! Application Goodbye!")