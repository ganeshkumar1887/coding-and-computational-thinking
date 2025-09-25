phonebook = {}

while True:
    print("\n1. Add Contact\n2. Delete Contact\n3. Search Contact\n4. Display All\n5. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        number = input("Enter number: ")
        phonebook[name] = number
    elif choice == 2:
        name = input("Enter name to delete: ")
        phonebook.pop(name, "Not Found")
    elif choice == 3:
        name = input("Enter name to search: ")
        print(phonebook.get(name, "Not Found"))
    elif choice == 4:
        print(phonebook)
    elif choice == 5:
        break
