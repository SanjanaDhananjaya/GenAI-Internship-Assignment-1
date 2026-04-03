def run():
    try:
        num = int(input("Enter number: "))
        r = int(input("Enter range: "))

        for i in range(1, r+1):
            print(f"{num} x {i} = {num*i}")
    except:
        print("Invalid input!")