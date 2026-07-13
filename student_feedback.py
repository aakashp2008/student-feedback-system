def add_feedback():
    name = input("Enter Student Name: ")
    feedback = input("Enter Feedback: ")

    file = open("feedback.txt", "a")
    file.write(f"Name: {name}, Feedback: {feedback}\n")
    file.close()

    print("Feedback submitted successfully!")

def view_feedback():
    try:
        file = open("feedback.txt", "r")
        print("\n=== Student Feedback ===")
        print(file.read())
        file.close()
    except FileNotFoundError:
        print("No feedback found.")

while True:
    print("\n=== Student Feedback System ===")
    print("1. Submit Feedback")
    print("2. View Feedback")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_feedback()

    elif choice == "2":
        view_feedback()

    elif choice == "3":
        print("Thank you for using Student Feedback System!")
        break

    else:
        print("Invalid choice. Please try again.")
