from operations import *

while True:

    print("\n                       TO-DO APPLICATION                 ")
    print("1. ADD")
    print("2. VIEW")
    print("3. COMPLETE")
    print("4. DELETE")
    print("5. EXIT")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_task()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Exiting... Thank You")
        break

    else:
        print("Invalid Choice")