# p4_exceptions.py - Safe Menu Program
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P4
# Date: November 19, 2026


def display_menu():
    print("\n=== SAFE MENU PROGRAM ===")
    print("1. Divide two numbers")
    print("2. Open a file")
    print("3. Exit")
    print("=========================")


def divide_numbers():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        result = first / second
    except ValueError:
        # The user typed letters instead of a number
        print("Error: Please enter numbers only.")
    except ZeroDivisionError:
        # The second number was 0
        print("Error: You cannot divide by zero.")
    else:
        # Runs only if there was no error
        print("Result:", result)
    finally:
        # Runs every time, with or without an error
        print("Division finished.")


def open_file():
    file_name = input("Enter the file name: ")
    try:
        file = open(file_name, "r")
        contents = file.read()
        file.close()
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        # On Windows this also happens when the name is a folder
        print("Error: Cannot open that. It may be a folder or a locked file.")
    except UnicodeDecodeError:
        # The file is not a text file, for example a picture
        print("Error: This is not a text file.")
    except OSError:
        # Any other file problem, for example a name with < or >
        print("Error: Invalid file name.")
    else:
        print("=== File contents ===")
        print(contents)
    finally:
        print("File operation finished.")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


main()


# FUNCTION 1 FLOW: display_menu ==============
# display_menu() called
#   |
#   v
# print the title, choices 1 to 3, and the closing line
#   |
#   v
# go back to main()


# FUNCTION 2 FLOW: divide_numbers ============
# divide_numbers() called
#   |
#   v
# try: user types "10" and "2" -> result = 5.0
#   |
#   v
# no error -> else: print "Result: 5.0"
#   |
#   v
# finally: print "Division finished."
#
# If the user types "abc":
# float("abc") fails -> except ValueError -> finally
#
# If the user types "10" and "0":
# 10.0 / 0.0 fails -> except ZeroDivisionError -> finally


# FUNCTION 3 FLOW: open_file =================
# open_file() called
#   |
#   v
# user types a file name
#   |
#   v
# try: open -> read -> close
#   |
#   v
# no error -> else: print the file contents
#   |
#   v
# finally: print "File operation finished."
#
# If there is an error, else is skipped and finally still runs:
# "missing.txt"             -> FileNotFoundError  -> File not found
# "screenshots" (a folder)  -> PermissionError    -> Cannot open that
# "screenshots/invalid.png" -> UnicodeDecodeError -> Not a text file
# "a<b"                     -> OSError            -> Invalid file name


# FUNCTION 4 FLOW: main ======================
# main() called
#   |
#   v
# while True:
#   |
#   v
# display_menu() -> user types a choice
#   |
#   v
# "1" -> divide_numbers()  -> back to the top
# "2" -> open_file()       -> back to the top
# other -> "Invalid choice" -> back to the top
# "3" -> print "Goodbye!"  -> break (program ends)
