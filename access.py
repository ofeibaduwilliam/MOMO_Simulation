import csv, sys

def main():
    customers = []
    vendors = []
    with open("telestar_customer.csv") as file:
        reader = csv.reader(file)
        for row in reader:
            customers.append({"number": row[0], "name":row[1]})
    with open("merchant_list.csv") as file:
        reader = csv.reader(file)
        for row in reader:
            vendors.append({"number": row[0], "name":row[1]})
    
    number = int(input("Enter the number of the vendor or person to send money to: ").strip())
    for row in customers:
        if number == int(row["number"]):
            print(f"You want to send money to {row["name"]}")
        else:
            continue

    vendor_number = int(input("Enter the number of the vendor or person to send money to: ").strip())
    for row in vendors:
        if vendor_number == int(row["number"]):
            print(f"You want to send money to {row["name"]}")
        else:
            continue
    sys.exit()

if __name__== "__main__":
    main()
