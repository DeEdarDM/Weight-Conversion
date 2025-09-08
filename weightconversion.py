def weight_converter():
    print("=== Weight Converter ===")
    print("Options:")
    print("1. Kilograms to Pounds")
    print("2. Pounds to Kilograms")
    print("3. Kilograms to Grams")
    print("4. Grams to Kilograms")
    print("5. Pounds to Ounces")
    print("6. Ounces to Pounds")
    print("7. Exit")

    while True:
        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            kg = float(input("Enter weight in kilograms: "))
            print(f"{kg} kg = {kg * 2.20462:.2f} lbs")

        elif choice == "2":
            lbs = float(input("Enter weight in pounds: "))
            print(f"{lbs} lbs = {lbs / 2.20462:.2f} kg")

        elif choice == "3":
            kg = float(input("Enter weight in kilograms: "))
            print(f"{kg} kg = {kg * 1000:.2f} g")

        elif choice == "4":
            g = float(input("Enter weight in grams: "))
            print(f"{g} g = {g / 1000:.2f} kg")

        elif choice == "5":
            lbs = float(input("Enter weight in pounds: "))
            print(f"{lbs} lbs = {lbs * 16:.2f} oz")

        elif choice == "6":
            oz = float(input("Enter weight in ounces: "))
            print(f"{oz} oz = {oz / 16:.2f} lbs")

        elif choice == "7":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Please select between 1-7.")


# Run the program
weight_converter()
