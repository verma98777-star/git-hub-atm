ATM = 10000
while True:
    print("\n1.=====menu ATm=====")
    print("2. Display balance")
    print("3. Withdraw money")
    print("4. Deposit money")
    print("5. Statement")
    print("6. EXIT")
    choice = input("1,2,3,4,5,6:")
    if choice == '1':
        print("welcome to menu ATM")
    elif choice == '2':
        print("your balance is",ATM)
    elif choice == '3':
        withdraw = int(input("enter the amount you want to withdraw:"))
        if withdraw > ATM:
            print("insufficient balance")
        else:
            print("withdraw successful", withdraw)
    elif choice == '4':
        Deposit = int(input("enter the Deposit amount "))
        print("deposit successful", Deposit)
    elif choice == '5':
        print('  balance:', ATM)
        print(" your withdraw amount is", withdraw)
        print("your deposit amount is", Deposit)
        
    elif choice == '6':
        print("thank you have a good day")
        break
    else:
        print("invalid choice")
ATM =10000

