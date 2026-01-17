from algorithms_pkg.algorithms import dynamic_, fibonacci, behavioral, encryption, sorting, brute, random_card, factorial, search_, creational, structural

ALGORITHMS = {
    '1': ("Encryption", encryption.run),
    '2': ("Dynamic Programming (fibonacci)", fibonacci.run),
    '3': ("Sorting", sorting.run),
    '4': ("Brute Force", brute.run),
    '5': ("Randomised", random_card.run),
    '6': ("Recursion", factorial.run),
    '7': ("Search", search_.run),
    '8': ("Dynamic Programming (Palindrome)", dynamic_.run),
    '9': ("Behavioral Design Pattern (Tiny Bloodborne)", behavioral.run),
    '10': ("Creational Design Pattern (ER Character Creation)", creational.run),
    '11': ("Structural Design Pattern (Voltage)", structural.run)

}

def show_menu():
    print("\n=== Algorithms Menu ===\n")
    for key, (name, _) in ALGORITHMS.items():
        print(f"{key}. {name}")
    print("q. Quit\n")


def main():
    while True:
        show_menu()
        choice = input("select an option: ").strip()

        if choice == "q":
            print("goodbye")
            break

        if choice in ALGORITHMS:
            print()
            ALGORITHMS[choice][1]()
        else:
            print("please enter a valid option")

if __name__ == "__main__":
    main()
