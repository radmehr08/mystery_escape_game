def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print("There are two rooms you must escape!")
    print()


def play_room():
    has_key = False

    while True:
        print()
        print("ROOM 1")
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")

        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped Room 1!")
                return True
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        else:
            print()
            print("Invalid choice. Game over!")
            return False


def play_second_room():
    has_key = False

    while True:
        print()
        print("ROOM 2")
        print("What do you want to do?")
        print("1. Check the door")
        print("2. look under the shelf")
        print("3. Look on the drawer")

        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The final door opens!")
                print()
                print("================================")
                print(" CONGRATULATIONS! YOU ESCAPED!")
                print("           YOU WIN!")
                print("================================")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            print()
            print("You found an old book.")
            print("There is nothing useful inside.")

        elif choice == "3":
            if has_key:
                print()
                print("The drawer is empty.")
            else:
                print()
                print("You found a small golden key!")
                has_key = True

        else:
            print()
            print("Invalid choice. Game over!")
            return


def main():
    show_intro()

    if play_room():
        print()
        print("You enter the second room...")
        play_second_room()


main()