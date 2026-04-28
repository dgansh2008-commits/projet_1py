balance = 100000
trancition = []

while True :
    print ("__ATM MENU___")
    print("1. Display bank balane")
    print ("2. Deposit money")
    print("3.withdraw money ")
    print("4. show all Tranction")
    print("5. exit")

    choice = input ("enter your choice :")

    if choice =="1" :
        print("Your corrent bank balance is :",balance)

    elif choice =="2":
        amount = float(input("Enter amount to add : "))

        if amount <= 0 :
            print ("invalid choice, try again!")
            continue
        else :
            balance += amount
            trancition.append("Deposited : " + str(amount))   # ✅ FIX
            print ("amount added succesfully! ")
            print ("Total amount you add :",amount)

    elif choice == "3":
        amount = float(input("enter your amount to withdraw : "))

        if amount <= 0:
            print ("invalid amount, add more then 0 rupess ")
            continue

        if amount > balance:
            print ("inceficent balance to withdraw ")
        else :
            balance -= amount
            trancition.append("Withdrawn : " + str(amount))   # ✅ FIX
            print ("amount withdraw sucessfully!")
            print("total amount you withdraw is : ",amount)

    elif choice =="4":
        print ("__statments__")

        if not trancition :
            print ("no trenction in your account ")
        else :
            for tran in trancition :
                print (tran)

    elif choice=="5":
        print("thank you for your visit ")
        break

    else :
        print ("invalid choice")