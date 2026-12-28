import json
slang_dictionary = {
    "crash": "To sleep or rest somewhere.",
    "cooked": "Being in trouble or having no chance.",
    "ghosting": "Suddenly stopping communication with someone.",
    "scene": "A plan or situation.",
    "proxy": "Having someone mark attendance for you.",
    "lowkey": "Something you feel or think but don't express strongly.",
    "no cap": "Something that is true, without exaggeration.",
    "vibe": "The feeling or atmosphere of a person or place."
}

print("WELCOME TO THE CAMPUS SLANG DICTIONARY!")

try:
    with open("slang_dictionary.json", "r") as file:
        slang_dictionary = json.load(file)
    print("Your saved dictionary has been loaded!")

except FileNotFoundError:
    print("No saved dictionary found. Starting with the default terms.")

except (json.JSONDecodeError, ValueError):
    print("The saved dictionary could not be read. Starting with default terms.")

def save_dictionary():
    with open("slang_dictionary.json", "w") as file:
        json.dump(slang_dictionary, file, indent=4)

def search_term():
    term = input("Enter the slang term you want to search for: ").strip().lower()

    if term in slang_dictionary:
        print(f"{term}: {slang_dictionary[term]}")
    else:
        print("Term not found in the dictionary!")

def add_term():
    term = input("Enter the new slang term: ").strip().lower()

    if term in slang_dictionary:
        print("This term already exists! Try editing it instead.")
    elif term == "":
        print("Term cannot be empty!")
    else:
        meaning = input("Enter its meaning: ").strip()

        if meaning:
            slang_dictionary[term] = meaning
            save_dictionary()
            print(f"{term} has been added to the dictionary!")
        else:
            print("Meaning cannot be empty!")

def display_terms():
    if len(slang_dictionary) == 0:
        print("Your dictionary is empty!")
    else:
        print("\nHere are all the slang terms:")
        for term, meaning in sorted(slang_dictionary.items()):
            print(f"{term}: {meaning}")
def edit_term():
    term = input("Enter the term you want to edit: ").strip().lower()

    if term in slang_dictionary:
        print(f"Current meaning: {slang_dictionary[term]}")
        new_meaning = input("Enter the new meaning: ").strip()

        if new_meaning:
            slang_dictionary[term] = new_meaning
            print("Meaning updated successfully!")
        else:
            print("Meaning cannot be empty!")
    else:
        print("Term not found!")

def delete_term():
    term = input("Enter the term you want to delete: ").strip().lower()

    if term in slang_dictionary:
        del slang_dictionary[term]
        print(f"{term} has been deleted!")
    else:
        print("Term not found!")


while True:
    print("\n------- MENU -------")
    print("1. Search for a term")
    print("2. Add a new term")
    print("3. Display all terms")
    print("4. Edit a term")
    print("5. Delete a term")
    print("6. Quit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        search_term()

    elif choice == "2":
        add_term()

    elif choice == "3":
        display_terms()

    elif choice == "4":
        edit_term()

    elif choice == "5":
        delete_term()

    elif choice == "6":
        print("Thank you for using the Campus Slang Dictionary!")
        break

    else:
        print("Invalid choice! Please select a number between 1 and 6.")
