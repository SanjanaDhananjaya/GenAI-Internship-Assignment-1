def run():
    try:
        n = int(input("How many numbers? "))
        nums = []

        for i in range(n):
            nums.append(float(input(f"Enter number {i+1}: ")))

        print("Sum:", sum(nums))
        print("Average:", sum(nums)/n)
        print("Maximum:", max(nums))
        print("Minimum:", min(nums))
    except:
        print("Invalid input!")