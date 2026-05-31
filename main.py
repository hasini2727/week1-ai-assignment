import json
import random
from datetime import datetime

file = open("tips.json", "r")
data = json.load(file)
file.close()

name = input("Enter your name: ")

print("\nHello", name, "! Welcome to Smart Student Assistant\n")

while True:
    print("MENU")
    print("1. Generate Study Tip")
    print("2. Generate Motivation Quote")
    print("3. Display Current Date & Time")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        tip = random.choice(data["study_tips"])
        print("\nStudy Tip:", tip)

        file = open("output.txt", "a")
        file.write("Study Tip: " + tip + "\n")
        file.close()

    elif choice == "2":
        quote = random.choice(data["motivation_quotes"])
        print("\nMotivation Quote:", quote)

        file = open("output.txt", "a")
        file.write("Motivation Quote: " + quote + "\n")
        file.close()

    elif choice == "3":
        current_time = datetime.now()
        print("\nCurrent Date & Time:", current_time)

        file = open("output.txt", "a")
        file.write("Current Date & Time: " + str(current_time) + "\n")
        file.close()

    elif choice == "4":
        print("\nThank you for using Smart Student Assistant!")
        break

    else:
        print("\nInvalid Choice! Please try again.")