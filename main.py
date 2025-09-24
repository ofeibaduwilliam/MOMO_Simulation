import sys, csv

def main():
    customer_pin = 7209
    balance = float(1000)
    customers = []
    vendors = []
    with open("telestar_customer.csv") as cust:
        reader = csv.DictReader(cust)
        for row in reader:
            customers.append(row)
    with open("merchant_list.csv") as merch:
        reader = csv.DictReader(merch)
        for row in reader:
            vendors.append(row)
    code = input("Enter the hascode: ").strip()
    if code == "*150#":
        ...
    else:
        sys.exit()
    

if __name__== "__main__":
    main()