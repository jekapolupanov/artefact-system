# ------------------------------------------------------------
# Artefact Management System
# Local Heritage Community (LHC) centre
#
# A simple menu-driven program that lets staff:
#   1. Add a new artefact
#   2. Update the condition of an artefact
#   3. View all artefacts
#   4. Search for an artefact by name
#
# Data is stored in a list of dictionaries (no database).
# Only built-in Python features are used.
# ------------------------------------------------------------

# Allowed condition values (a tuple, because this list never changes)
VALID_CONDITIONS = ("Good", "Damaged", "Under repair")

# Maximum length allowed for any text the user types in
MAX_TEXT_LENGTH = 50

# Main storage: a list where each artefact is a dictionary.
# A few sample artefacts are added so the program can be tested straight away.
artefacts = [
    {"name": "Old photograph", "category": "Photograph",
     "location": "Display case B", "condition": "Good"},
    {"name": "Handwritten letter from 1940", "category": "Document",
     "location": "Archive box", "condition": "Damaged"},
]


def get_text_input(prompt):
    """Ask the user for text and keep asking until it is valid.
    Valid means: not empty and not longer than MAX_TEXT_LENGTH."""
    while True:
        value = input(prompt).strip()          # remove spaces at the start/end
        if value == "":
            print("Error: this field cannot be empty. Please try again.")
        elif len(value) > MAX_TEXT_LENGTH:
            print("Error: please use", MAX_TEXT_LENGTH, "characters or fewer.")
        else:
            return value


def get_number_choice(prompt, lowest, highest):
    """Ask the user for a whole number between lowest and highest.
    Keeps asking until a valid number is entered."""
    while True:
        choice = input(prompt).strip()
        try:
            number = int(choice)               # may raise ValueError
        except ValueError:
            print("Error: please enter a whole number.")
            continue
        if lowest <= number <= highest:
            return number
        print("Error: please enter a number from", lowest, "to", str(highest) + ".")


def find_artefact(name):
    """Return the artefact dictionary whose name matches exactly
    (ignoring upper/lower case), or None if there is no match."""
    for artefact in artefacts:
        if artefact["name"].lower() == name.lower():
            return artefact
    return None


def choose_condition():
    """Show the condition options and return the one the user picks."""
    print("Condition options:")
    for number, condition in enumerate(VALID_CONDITIONS, start=1):
        print(" ", number, "-", condition)
    choice = get_number_choice("Choose a condition (1-3): ", 1, len(VALID_CONDITIONS))
    return VALID_CONDITIONS[choice - 1]       # list positions start at 0


def add_artefact():
    """Ask for the details of a new artefact and add it to the list."""
    print("\n--- Add New Artefact ---")
    name = get_text_input("Artefact name: ")

    # Stop duplicate names so that search and update stay clear
    if find_artefact(name) is not None:
        print("Error: an artefact called '" + name + "' already exists.")
        return

    category = get_text_input("Category (e.g. Photograph, Document): ")
    location = get_text_input("Display location (e.g. Display case B): ")
    condition = choose_condition()

    new_artefact = {"name": name, "category": category,
                    "location": location, "condition": condition}
    artefacts.append(new_artefact)
    print("Artefact '" + name + "' added successfully.")


def update_condition():
    """Change the condition of an artefact that already exists."""
    print("\n--- Update Artefact Condition ---")
    if len(artefacts) == 0:
        print("There are no artefacts to update.")
        return

    name = get_text_input("Enter the name of the artefact to update: ")
    artefact = find_artefact(name)
    if artefact is None:
        print("Error: no artefact called '" + name + "' was found.")
        return

    print("Current condition:", artefact["condition"])
    artefact["condition"] = choose_condition()
    print("Condition of '" + artefact["name"] + "' updated to",
          artefact["condition"] + ".")


def show_artefact(artefact):
    """Print the details of one artefact in a neat layout."""
    print("Name:      ", artefact["name"])
    print("Category:  ", artefact["category"])
    print("Location:  ", artefact["location"])
    print("Condition: ", artefact["condition"])
    print("-" * 40)


def view_all_artefacts():
    """Print every artefact stored in the system."""
    print("\n--- All Artefacts ---")
    if len(artefacts) == 0:
        print("There are no artefacts in the system yet.")
        return
    for artefact in artefacts:
        show_artefact(artefact)
    print("Total artefacts:", len(artefacts))


def search_artefact():
    """Search by name. Any artefact whose name contains the
    search text (ignoring case) is shown."""
    print("\n--- Search Artefact ---")
    search_text = get_text_input("Enter artefact name to search for: ")
    matches = []
    for artefact in artefacts:
        # compare in lower case so "LETTER" and "letter" both match
        if search_text.lower() in artefact["name"].lower():
            matches.append(artefact)

    if len(matches) == 0:
        print("No artefact found matching '" + search_text + "'.")
    else:
        print(len(matches), "match(es) found:")
        for artefact in matches:
            show_artefact(artefact)


def show_menu():
    """Print the main menu."""
    print("\n===== LHC Artefact Management System =====")
    print("1. Add new artefact")
    print("2. Update artefact condition")
    print("3. View all artefacts")
    print("4. Search artefact by name")
    print("5. Exit")


def main():
    """Main loop: show the menu and run the chosen option until Exit."""
    while True:
        show_menu()
        choice = get_number_choice("Enter your choice (1-5): ", 1, 5)
        if choice == 1:
            add_artefact()
        elif choice == 2:
            update_condition()
        elif choice == 3:
            view_all_artefacts()
        elif choice == 4:
            search_artefact()
        else:
            print("Goodbye!")
            break


# Only run the program when this file is run directly
if __name__ == "__main__":
    main()
