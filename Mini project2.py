while True:
    print("----- Electricity Bill Menu -----")
    print("1. Calculate Electricity Bill")
    print("2. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        units = int(input("Enter number of units consumed: "))
        bill = 0

        if units <= 100:
            bill = units * 1
        elif units <= 200:
            bill = (100 * 1) + (units - 100) * 2
        else:
            bill = (100 * 1) + (100 * 2) + (units - 200) * 3

        print("Total Electricity Bill = Rs.", bill)

    elif choice == 2:
        print("Thank you for using Electricity Bill System")
        break
    else:
        print("Invalid choice")
