class Family:
    def __init__(self, name="", age=""):
        self.name = name
        self.age = age

    def add_member(self):
        self.name = input("Enter the member's name: ")
        self.age = input(f"Enter the age of {self.name}: ")

        print(f"Family member is {self.name}.")
        print(f"The age of {self.name} is {self.age}.")

        # Append to file so data is preserved
        with open("myfile.txt", "a") as f:
            f.write(f"{self.name}:{self.age}\n")


# first entry
member = Family()
member.add_member()

while True:
    choice = input(
        "\n1 - Add another member\n2 - Exit\n3 - Show file content\n4 - Search by name\nYour choice: "
    )

    if choice == "1":
        member = Family()
        member.add_member()

    elif choice == "3":
        with open("myfile.txt", "r") as f:
            print("\n--- File Content ---")
            print(f.read())

    elif choice == "4":
        name_to_search = input("Enter the name to search: ")
        found = False
        with open("myfile.txt", "r") as f:
            for line in f:
                name, age = line.strip().split(":")
                if name_to_search == name:
                    print(f"{name} is {age} years old.")
                    found = True
                    break
        if not found:
            print("No name found.")

    elif choice == "2":
        print("Goodbye...")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3 or 4.")
