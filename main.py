#expenses tracker projects 

expenselist = [] #list of all expenses in form of dicrtionary
print("Welcome to the Expenses Tracker. and please reduce expenses")

while True:
    print ("==Menu==")
    print("1. Add Expense")
    print("2. View all Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice : ")

    if choice == '1':
        date = input("Enter the date of expense ")
        category = input("type of expense (food, travel, shopping, etc.) ")
        discription = input("Enter more details about the expense ")
        amount = float(input("Enter the amount of expense "))

        expenses = {
            "date": date,
            "category": category,
            "description": discription,
            "amount": amount
        }

        expenselist.append(expenses)
        print(" \n Expense added successfully!")

#view all expenses
    elif choice == '2':
        if(len(expenselist) == 0):
            print("No expenses found. Go spend first.")

        else:
            print("===there are your expenses===")
            count = 1
            for each_expense in expenselist:
                print(f"expense number {count} -> {each_expense['date']} | {each_expense['category']} | {each_expense['description']} | {each_expense['amount']}")
                count = count + 1

#view total expenses
    elif choice == '3':
        total = 0
        for each_expense in expenselist:
            total = total + each_expense['amount']

        print( "\n Total expenses: ", total)

#exit
    elif choice == '4':
        print("Thank you for using the Expenses Tracker. Goodbye!")
        break

    else:
        print("INVALID CHOICE. PLEASE TRY AGAIN.")