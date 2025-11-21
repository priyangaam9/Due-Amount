def due_amount():
    bill = float(input("Enter the bill amount: "))
    pay = float(input("Enter how much you paid: "))
    change = pay - bill 
    print("The due amount is", change)
due_amount()

