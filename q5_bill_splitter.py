def run():
    try:
        total = float(input("Enter total bill: "))
        people = int(input("Number of people: "))
        tax = float(input("Tax %: "))
        tip = float(input("Tip %: "))

        tax_amt = total * tax / 100
        after_tax = total + tax_amt
        tip_amt = after_tax * tip / 100
        final = after_tax + tip_amt
        per_person = final / people

        print("\n=== BILL ===")
        print(f"Subtotal: ₹{total:.2f}")
        print(f"Tax: ₹{tax_amt:.2f}")
        print(f"After tax: ₹{after_tax:.2f}")
        print(f"Tip: ₹{tip_amt:.2f}")
        print(f"Total: ₹{final:.2f}")
        print(f"Per person: ₹{per_person:.2f}")
    except:
        print("Invalid input!")