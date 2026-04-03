def run():
    try:
        age = int(input("Enter age: "))
        day = input("Enter day: ").lower()
        tickets = int(input("Number of tickets: "))

        if age < 3:
            price = 0
        elif age <= 12:
            price = 150
        elif age <= 59:
            price = 300
        else:
            price = 200

        total = price * tickets

        if day in ["friday", "saturday", "sunday"]:
            discount = total * 0.2
        else:
            discount = 0

        final = total - discount

        print("Base price:", total)
        print("Discount:", discount)
        print("Final price:", final)

    except:
        print("Invalid input!")