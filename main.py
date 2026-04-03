print('Run main menu from provided code in chat')
def main():
    while True:
        print("\n=== PYTHON ASSIGNMENT MENU ===")
        print("1. Bio Card")
        print("2. Simple Calculator")
        print("3. String Manipulator")
        print("4. Age Calculator")
        print("5. Bill Splitter")
        print("6. Grade Calculator")
        print("7. Temperature Converter")
        print("8. Leap Year Checker")
        print("9. Ticket Pricing")
        print("10. ATM")
        print("11. Patterns")
        print("12. Multiplication Table")
        print("13. Sum & Average")
        print("14. Factorial")
        print("15. Prime Checker")
        print("16. Guessing Game")
        print("17. Palindrome")
        print("18. Calculator Functions")
        print("19. Text Analysis")
        print("20. Number System")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            import q1_bio_card as q; q.run()
        elif choice == "2":
            import q2_calculator as q; q.run()
        elif choice == "3":
            import q3_string_manipulator as q; q.run()
        elif choice == "4":
            import q4_age_calculator as q; q.run()
        elif choice == "5":
            import q5_bill_splitter as q; q.run()
        elif choice == "6":
            import q6_grade_calculator as q; q.run()
        elif choice == "7":
            import q7_temperature_converter as q; q.run()
        elif choice == "8":
            import q8_leap_year as q; q.run()
        elif choice == "9":
            import q9_ticket_pricing as q; q.run()
        elif choice == "10":
            import q10_atm as q; q.run()
        elif choice == "11":
            import q11_patterns as q; q.run()
        elif choice == "12":
            import q12_multiplication_table as q; q.run()
        elif choice == "13":
            import q13_sum_average as q; q.run()
        elif choice == "14":
            import q14_factorial as q; q.run()
        elif choice == "15":
            import q15_prime_checker as q; q.run()
        elif choice == "16":
            import q16_guessing_game as q; q.run()
        elif choice == "17":
            import q17_palindrome as q; q.run()
        elif choice == "18":
            import q18_calculator_functions as q; q.run()
        elif choice == "19":
            import q19_text_analysis as q; q.run()
        elif choice == "20":
            import q20_number_system as q; q.run()
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()