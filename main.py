app_name = "Personal Toolkit"

app_version = "0.1"

developer = "Aldo Garcia"

total_modules = 13

debug_mode = True


print(app_name)
print(app_version)
print(developer)
print(total_modules)
print(debug_mode)

user_name = input("Enter your name: ")
print(f"Hello, {user_name}!")
search_query = input("What do you want to search for: ")
print(f"Searching for {search_query}...", (type(search_query)), sep="\n")

if debug_mode:
    print("Debug mode is enabled.")
else:
    print("Debug mode is disabled.")

while True:
    print("Welcome to the PersonalToolkit Menu!")
    print("1. File and Folder Finder")
    print("2. File Organizer")
    print("3. Exit the application")

    choice = input("Select an option from the PersonalToolKit Menu: ")

    if choice == "1":
        print("Opening File and Folder Finder ...")
    elif choice == "2":
        print("Opening File organizer ...")
    elif choice == "3":
        print("exiting the application ..." )
        break
    else:
        print("Invalid option. Please select a valid option from the menu.")

