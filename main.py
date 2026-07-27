def investigate():
    print("\nYou arrive at the crime scene.")
    print("Where do you want to investigate?")
    print("1. Examine the body")
    print("2. Search the room")
    print("3. Question the neighbor")

    clue_count = 0

    while True:
        choice = input("\nChoose (1-3) or type 'done' to continue: ")

        if choice.lower() == "done":
            break

        if choice == "1":
            print("\nVictim was poisoned. You find a strange note in their pocket.")
            clue_count += 1
        elif choice == "2":
            print("\nYou discover a broken coffee mug and muddy footprints.")
            clue_count += 1
        elif choice == "3":
            print("\nThe neighbor heard an argument around 9 PM.")
            clue_count += 1
        else:
            print("Invalid choice.")

    return clue_count


def suspect_interview():
    suspects = {
        "1": ("Alice", "The business partner"),
        "2": ("Brian", "The jealous neighbor"),
        "3": ("Clara", "The victim's cousin")
    }

    print("\nSuspects")
    for key, value in suspects.items():
        print(f"{key}. {value[0]} - {value[1]}")

    choice = input("\nWho would you like to question? ")

    if choice == "1":
        print("\nAlice claims she was at work all night.")
    elif choice == "2":
        print("\nBrian seems nervous and changes his story several times.")
    elif choice == "3":
        print("\nClara says she inherited nothing from the victim.")
    else:
        print("You question no one.")


def final_accusation():
    print("\nWho is the murderer?")
    print("1. Alice")
    print("2. Brian")
    print("3. Clara")

    answer = input("Your accusation: ")

    if answer == "2":
        print("\n🎉 Correct!")
        print("Brian's muddy boots matched the footprints.")
        print("The poison was hidden in the victim's coffee.")
        return True
    else:
        print("\n❌ Wrong accusation.")
        print("The real killer escapes justice.")
        return False


def main():
    print("=" * 40)
    print("      DETECTIVE: MURDER MYSTERY")
    print("=" * 40)
    name = input("Enter your name: ")
    print(f"\nYou are Detective {name}.")
    print("A wealthy businessman has been murdered.")
    print("Your mission is to solve the case.")

    clues = investigate()

    print(f"\nYou collected {clues} clues.")

    suspect_interview()

    solved = final_accusation()

    if solved:
        print("\nCase Closed.")
    else:
        print("\nCase Unsolved.")


if __name__ == "__main__":
    main()