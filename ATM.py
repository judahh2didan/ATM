import getpass
import datetime

print("=== Welcome to SecureBank Uganda ===")

account_owner = "Lugemwa Jude Tadeo"
correct_pin = "1234"
atempts = 3
taxD = 1000
taxW = 1200
balance = 502700

# PIN validation 
while atempts > 0:
    try: 
        pin_input = getpass.getpass("\nEnter your PIN: ")
        if pin_input == correct_pin:
            print(f"\nWelcome, {account_owner}!")
            break
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Invalid PIN. {attempts} {'attempt' if attempts == 1 else 'attempls'} remaining")
            else:
                print("\nAccount locked. Please contact customer support.")
                exit()
    except Exception as e:
        print("Error reading PIN:", str(e))
        

while True:
        
    print("\nPlease choose an option:")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


    try:
        date = datetime.date.today()

        choice = int(input("\nEnter your choice (1-4): "))

        if choice == 1:
            print(f"\ncurrent Balance: {balance:,}UGX")
            
        elif choice == 2:
            while True:
                try:
                    amount = int(input("\nEnter deposit amount (UGX): "))
                    if 10000 <= amount <= 15000000:
                        balance += amount
                        balance -= taxD
                        
                        print(f"\n=============SECURE_BANK=============="
                                                "\nRECIEPT"
                                    "\nAcc number             ***********5674"
                                    "\nSB_ATM_KLARD           Kampala ATM"
                                    f"\nDate of transaction    {date}" 
                                    f"\nDeposited amount       {amount:} UGX"
                                    f"\nTax deducted           {taxD} UGX"
                                    f"\nNew balance            {balance} UGX"


                                "\n\nThank you for using Secure Bank!!!"
                            )
                        break
                    else:
                        print("Amount must be between 10,000 and 15,000,000")
                except ValueError:
                    print("Invalid amount. Please enter numbers only.")

        elif choice == 3:
            while True:
                try:
                    amount = int(input("\nEnter withdrawal amount (UGX): "))
                    if amount < 10000:
                        print("Withdrawal amount must be at least 10,000 UGX")
                    elif amount > 1500000:
                        print("Withdrawal amount cannot exceed 15,000,000 UGX")
                    elif amount > balance:
                        print(f"Insufficient funds. Current balance: {balance:,}")
                    else:
                        balance -= amount
                        balance -= taxW
                        
                        print(f"\n=============SECURE_BANK=============="
                                                "\nRECIEPT"
                                    "\nAcc number             ***********5674"
                                    "\nSB_ATM_KLARD           Kampala ATM"
                                    f"\nDate of transaction    {date}" 
                                    f"\nWithdrawn amount       {amount:} UGX"
                                    f"\nTax deducted           {taxW} UGX"
                                    f"\nNew balance            {balance} UGX"


                                "\n\nThank you for using Secure Bank!!!")
                        break
                except ValueError:
                    print("\nInvalid amount. Please enter numbers only.")
            
        elif choice == 4:
            print("\nThank you for banking with us!")
            exit()
            
        else:
            print("Invalid choice. Please select 1-4")
        
    except ValueError:
        print("Invalid input. Please enter a number between 1-4")
            
                    