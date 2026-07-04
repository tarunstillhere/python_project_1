Student = {}

while True:
        
    print("\n-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit Program")

    choice = input("Enter your choice: ")

        
    # Add Student
    if choice == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks :"))
        Student[name] = marks
        print(f"{name} Successfully Added!")

    elif choice == "2":
        if not Student:
            print("No Records found, please Add Student!")
        else:
            for name, marks in Student.items():
                print(f"{name}: {marks}")

    elif choice == "3":
        name = input("Enter Student Name: ")

        if name in Student:
            marks = Student[name]
            if marks >= 40:
                print(f"You Passed! with Score {marks}")
            else:
                print("Better luck next time!")

        else:
            print("No Student Found!")

    elif choice == "4":
        print("Exiting...")
        break


    else:
        print("Invalid Number, please Enter the valid number.")

