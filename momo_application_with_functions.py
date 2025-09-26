import sys, csv, random, time
# Problem Set 2, MOMO Application with Functions

# -----------------------------------
# Helper code
# You don't need to understand this helper code,
# but you will have to know how to use the functions
# (so be sure to read the docstrings!)
#Description of functions to be implemented:


def transfer_money(account_balance, password, customer_list, history):
    
    '''
    account_balance (float) : User's current account balance
    password (int) : User' s MOMO pin
    Transfers an amount to a Telestar customer after authorization
    Returns account_balance
    '''

    print("\nTransfer Money:")
    print("1. Telestar Network")
    print("2. Other Networks")
    active = True
    while active:
        try:
            choice = int(input("Enter your transfer choice: ").strip())
        except ValueError:
            print("Invalid Entry")
            continue
        else:
            if choice == 1:
                not_verified = True
                while not_verified:
                    number = input("Enter the recipient's TeleStar phone number (should start with 059): ").strip()
                    verify = input("Verify the phone number by entering it again: ").strip()
                    if number == verify and number.startswith("059") and any(number == pnumber[0] for pnumber in customer_list ):
                        for pnumber, ncustomer in customer_list:
                            if pnumber == number:
                                name_customer = ncustomer
                        break
                    else:
                        print("Number does not match or is not in database")
                        continue
                while True:
                    while True:
                        try:
                            amount = float(input("Enter the amount that you want to transfer: ").strip())
                        except ValueError:
                            print("Invalid entry")
                        else:
                            break
                    if amount > account_balance or amount < 0:
                        print("Your balance is not enough to complete the transaction")
                        continue
                    else: 
                        break
                elevy = amount * 0.01
                pin = input(f"Enter your MOMO pin to authorize transfer to {name_customer}: ").strip()
                if pin == str(password):
                    account_balance = account_balance - 0.2 - elevy - amount
                    print(f"GHS {amount:.2f} has been sent successfully to {name_customer}, with E-levy charge of GHS{elevy:.2f}")
                    print("Service Charge: GHS 0.20")
                    print(f"New balance: GHS{account_balance:.2f}")
                    #The Feature of the keeping track of information
                    time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                    form = "Transfer of money"
                    format = {
                        "Timestamp": time_of_action,
                        "Type": form,
                        "Amount(GHS)": amount,
                        "Charges(GHS)": f"{0.2 + elevy}" ,
                        "Balance After": account_balance,
                        "Status" : "Success",
                        "Recipient" : "Owner",
                    }
                    history.append(format)
                    return account_balance, history
                else:
                    sys.exit("Incorrect pin")


            else:
                print("Service not available")
                break

            
            
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    #pass

def momopay_paybill(account_balance, merchant_list, history):
    '''
    account_balance (float) : User's current account balance
    Allows customers to make payments with merchant IDs
    Returns account_balance
    '''
    print("MomoPay/Paybill:")
    while True:
        id = input("Enter the 6-digit Merchant ID: ").strip()
        if len(id) == 6 and any(id == example[0] for example in merchant_list):
            for merch_id, merch_name in merchant_list:
                if id == merch_id:
                    id_name = merch_name
                    break
            print(f"Proceed to make payment to merchant, {merch_name}")
            while True:
                while True:
                    try:
                        amount = float(input("Enter the amount to pay: "))
                    except ValueError:
                        print("Invalid amount entered")
                    else:
                        break
                if amount > account_balance or amount < 0:
                        print("Your balance is not enough to complete the transaction")
                        continue
                else: 
                    elevy = amount * 0.01
                    account_balance = account_balance - elevy - amount
                    print(f"GHS{amount:.2f} has been paid successfully to {merch_name}, with E-levy charge of GHS{elevy:.2f}")
                    print(f"New balance: GHS{account_balance:.2f}")
                    #The Keeping transfer history thing
                    time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                    form = "Momo Paybill"
                    format = {
                        "Timestamp": time_of_action,
                        "Type": form,
                        "Amount(GHS)": amount,
                        "Charges(GHS)": f"{elevy}" ,
                        "Balance After": account_balance,
                        "Status" : "Success",
                        "Recipient" : "Owner",
                    }
                    history.append(format)
                    return account_balance, history
        else: 
            print("Invalid Merchant ID")
            continue

    # FILL IN YOUR CODE HERE AND DELETE "pass"
    

def airtime_bundle(account_balance, history):
    '''account_balance (float) : User's current account balance
    Allows customers to buy airtime and data bundles of choice
    Returns account_balance'''
    print("Airtime and Bundles")
    print("1. Buy Airtime\n2. Buy Bundles")
    while True:
        while True:
            try:
                choice = int(input("Enter your choice: ").strip())
            except ValueError:
                print("Invalid entry")
            else:
                break
        if choice == 1 or choice==2:
            if choice == 1:
                print("Buy Airtime:")
                while True:
                    while True:
                        try:
                            airtime = float(input("How much airtime do you want to buy: "))
                        except ValueError:
                            print("Invalid Entry")
                        else:
                            break
                    if airtime > account_balance or airtime < 0.0:
                        print("Your balance is not enough to complete the transaction")
                        continue
                    else:
                        account_balance = account_balance - airtime
                        print(f"You have successfully purchased airtime worth {airtime}")
                        print(f"New balance: GHS{account_balance:.2f}")
                        #The Keeping transfer history thing
                        time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                        form = "Airtime Purchase"
                        format = {
                            "Timestamp": time_of_action,
                            "Type": form,
                            "Amount(GHS)": amount,
                            "Charges(GHS)": f"{0.0}" ,
                            "Balance After": account_balance,
                            "Status" : "Success",
                            "Recipient" : "Owner",
                        }
                        history.append(format)
                        return account_balance, history
            elif choice == 2:
                while True:
                    print("Buy Bundles:")
                    print("1. GHC 5 (280 MB)")
                    print("2. GHC 10 (667 MB)")
                    print("3. GHC 100 (10GB)")
                    print("4. Flexi-Bundle (GHS0 - GHS400)")
                    bundle_type = input("Choose your bundle type: ").strip()
                    if bundle_type == "1" or bundle_type == "2" or bundle_type == "3" or bundle_type == "4":
                        if bundle_type == "1":
                            amount = 5.0
                            data = "280 MB"
                            if amount > account_balance or amount < 0.0:
                                print("Your balance is not enough to complete the transaction")
                                continue
                            else:
                                account_balance = account_balance - amount
                                print(f"You have successfully purchased {data} for {amount:.2f}")
                                print(f"New balance: GHS{account_balance:.2f}")
                                #The Keeping transfer history thing
                                time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                                form = "Data Purchase"
                                format = {
                                    "Timestamp": time_of_action,
                                    "Type": form,
                                    "Amount(GHS)": amount,
                                    "Charges(GHS)": f"{0.0}" ,
                                    "Balance After": account_balance,
                                    "Status" : "Success",
                                    "Recipient" : "Owner",
                                }
                                history.append(format)
                                return account_balance, history
                        elif bundle_type == "2":
                            amount = 10.0
                            data = "667 MB"
                            if amount > account_balance or amount < 0.0:
                                print("Your balance is not enough to complete the transaction")
                                continue
                            else:
                                account_balance = account_balance - amount
                                print(f"You have successfully purchased {data} for {amount:.2f}")
                                print(f"New balance: GHS{account_balance:.2f}")
                                #The Keeping transfer history thing
                                time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                                form = "Data Purchase"
                                format = {
                                    "Timestamp": time_of_action,
                                    "Type": form,
                                    "Amount(GHS)": amount,
                                    "Charges(GHS)": f"{0.0}" ,
                                    "Balance After": account_balance,
                                    "Status" : "Success",
                                    "Recipient" : "Owner",
                                }
                                history.append(format)
                                return account_balance, history
                        elif bundle_type == "3":
                            amount = 100.0
                            data = "10 GB"
                            if amount > account_balance or amount < 0.0:
                                print("Your balance is not enough to complete the transaction")
                                continue
                            else:
                                account_balance = account_balance - amount
                                print(f"You have successfully purchased {data} for {amount:.2f}")
                                print(f"New balance: GHS{account_balance:.2f}")
                                #The Keeping transfer history thing
                                time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                                form = "Data Purchase"
                                format = {
                                    "Timestamp": time_of_action,
                                    "Type": form,
                                    "Amount(GHS)": amount,
                                    "Charges(GHS)": f"{0.0}" ,
                                    "Balance After": account_balance,
                                    "Status" : "Success",
                                    "Recipient" : "Owner",
                                }
                                history.append(format)
                                return account_balance, history
                        elif bundle_type == "4":
                            while True:
                                while True:
                                    try:
                                        amount = float(input("Enter amount to purchacase: "))
                                    except ValueError:
                                        print("Invalid Entry")
                                    else:
                                        break
                                if amount > 400.0:
                                    print("Entry beyond range")
                                    continue
                                else:
                                    if amount > float(account_balance) or amount < 0.0:
                                        print("Your balance is not enough to complete the transaction.")
                                        continue
                                    else:
                                        account_balance = account_balance - amount
                                        data_received = (amount/0.01786) + (0.05 * amount)
                                        print(f"{data_received:.1f}MB Data Bundle worth GHS{amount:.2f} successfully purchased")
                                        print(f"New balance: GHS{account_balance:.2f}")
                                        #The Keeping transfer history thing
                                        time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                                        form = "Data Purchase"
                                        format = {
                                            "Timestamp": time_of_action,
                                            "Type": form,
                                            "Amount(GHS)": amount,
                                            "Charges(GHS)": f"{0.0}" ,
                                            "Balance After": account_balance,
                                            "Status" : "Success",
                                            "Recipient" : "Owner",
                                        }
                                        history.append(format)
                                        return account_balance, history
                    else:
                        print("Invalid Entry")
                        continue
            
            break
        else:
            continue

    # FILL IN YOUR CODE HERE AND DELETE "pass"
    

def allow_cashout(account_balance, password, history):
    '''
    account_balance (float) : User's current account balance
    password (int) : User' s MOMO pin
    Lets a random vendor send prompt for user to cash out a random amount
    Customers then authorize cashout prompt with pin
    Returns account_balance
    '''
    print("Allow Cashout")
    print("1. Yes\n2. No")
    while True:
        choice = input("Enter your choice: ").strip()
        if choice == "1" or choice == "2":
            if choice == "1":
                vendor = random.choice(["Evergreen Enterprise", "William's Cashout centre", "Random Dude enterprises", "The Process"])
                amount = random.randint(1, int(account_balance*0.5))
                print(f"Cashout for GHS{amount:.2f} to {vendor}")
                pin = input("Enter your MOMO PIN to authorize Cashout: ").strip()
                while True:
                    if pin == str(password):
                        account_balance = account_balance - amount - 4.1
                        print(f"Cashout made for GHS{amount:.2f} to {vendor}. Cashout fee of GHS4.10 was charged automatically from your wallet.")
                        print(f"Current balance: GHS{account_balance:.2f}")
                        #The Keeping transfer history thing
                        time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                        form = "Cashout"
                        format = {
                            "Timestamp": time_of_action,
                            "Type": form,
                            "Amount(GHS)": amount,
                            "Charges(GHS)": f"{4.10}" ,
                            "Balance After": account_balance,
                            "Status" : "Success",
                            "Recipient" : "Owner",
                        }
                        history.append(format)
                        return account_balance, history
                    else:
                        continue

            else:
                print("What are you even doing here?")
                break
        else:
            continue
    # FILL IN YOUR CODE HERE AND DELETE "pass"



def my_wallet(account_balance, password, history):
    '''
    account_balance (float) : User's current account balance
    password (int) : User' s MOMO pin
    Allows users to top up, view transaction history and change pin
    Returns account_balance, password
    '''    
    print("My Wallet:")
    print("1. Top Up Balance")
    print("2. Check Balance")
    print("3. Change MoMo Pin")
    print("4. Transaction History")
    while True:
        choice = input("Enter your choice: ")
        if choice in ["1", "2", "3", '4']:
            if choice == "1":
                while True:
                    try:
                        amount = float(input("Enter amount to top-up balance with: "))
                    except ValueError:
                        print("Invalid Entry")
                        continue
                    else:
                        break
                account_balance = account_balance + amount
                print(f"Balance top-up successful. New balance: GHS{account_balance:.2f}")
                #The Keeping transfer history thing
                time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
                form = "Balance Top-Up"
                format = {
                    "Timestamp": time_of_action,
                    "Type": form,
                    "Amount(GHS)": amount,
                    "Charges(GHS)": f"{0.0}" ,
                    "Balance After": account_balance,
                    "Status" : "Success",
                    "Recipient" : "Owner",
                    }
                history.append(format)
                return account_balance, password, history
            elif choice == "2":
                print(f"Your account balance is GHS{account_balance:.2f}")
                return account_balance, password
            elif choice == "3":
                while True:
                    pin = input("Enter your MoMo Pin to change your pin: ").strip()
                    if pin == str(password):
                        while True:
                            new_pin = input("Enter your new 4-digit MoMo Pin: ").strip()
                            if len(new_pin) == len(password) and new_pin.isdigit():
                                password = int(new_pin)
                                print("MoMo Pin successfully changed!")
                                return account_balance, password, history
                            else:
                                print("Invalid Entry")
                                continue
                        
                    else:
                        print("Invalid Entry")
                        continue
            elif choice == "4":
                print("--------------------------------------------")
                for activity in history:
                    for item in activity.items:
                        print(f"{item}: {activity[item]}")
                        print("--------------------------------------------")
                return account_balance, password, history
            break
        else:
            print("Invalid Entry")
            continue
    return account_balance, password, history
    # FILL IN YOUR CODE HERE AND DELETE "pass"



def main():
    customers = []
    merchants = []
    transfer_history = []
    with open("telestar_customer_list.csv") as cust:
        reader = csv.DictReader(cust)
        customers = [(row["Phone Number"], row["Name of Customer"]) for row in reader]
        
    with open("merchant_list.csv") as merch:
        reader = csv.DictReader(merch)
        merchants = [(row["Vendor ID"], row["Vendor Name"]) for row in reader]

    current_balance = float(1000)  # Starting balance
    MOMO_pin = 7209  # User's 4-digit MOMO PIN
    start = True
    attempt = 0
    while start:
        hashcode = input("Enter the TeleStar code: ").strip()
        # Check if the entered code is correct
        if hashcode == "*150#":
            while True:

                # Display main menu
                print("\n\nWelcome to TeleStar Mobile Money! Please select an option:")
                print("1. Transfer Money")
                print("2. MOMO Pay")
                print("3. Airtime and Bundles")
                print("4. Allow Cash Out")
                print("5. My Wallet")

                # Main program based on user's choice, where function are called
                choice = int(input("Enter your choice: ").strip())
                if choice == 1:
                    current_balance, transfer_history = transfer_money(current_balance, MOMO_pin, customers, transfer_history)
                elif choice == 2:
                    current_balance, transfer_history = momopay_paybill(current_balance, merchants, transfer_history)
                elif choice == 3:
                    current_balance, transfer_history = airtime_bundle(current_balance, transfer_history)
                elif choice == 4:
                    current_balance, transfer_history = allow_cashout(current_balance, MOMO_pin, transfer_history)
                elif choice == 5:
                    current_balance, MOMO_pin, transfer_history= my_wallet(current_balance, MOMO_pin, transfer_history)

                # Ask if user wants to continue or exit
                exit_response = input("Do you want to perform another operation? (yes/no): ")
                if exit_response.lower().strip() != "yes":
                    print("Thank you for using our service!")
                    start = False
                    break
        else:
            print("Invalid short code. Please try again.")
            attempt += 1
        if attempt == 3:
            start = False
            print(f"You have exhausted the maximum number of {attempt} attempts. Please restart the program")


if __name__ == "__main__":
    main()
    '''
    time_of_action = str(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))
    form =
    format = {
        "Timestamp": time_of_action
        "Type": form
        "Amount(GHS)": amount
        "Charges(GHS)": 0
        "Balance After": current_balance
        "Status" : "Success"
        "Recipient" : "Owner"
    }
    '''

