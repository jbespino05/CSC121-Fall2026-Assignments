
# Structural Beam Calculator
# Commit 1: PROTOTYPE_LIFT
# Educational beam analysis tool

def point_load():
    print("\n--- Concentrated Load at Midspan ---")

    length = float(input("Enter beam length (ft): "))
    load = float(input("Enter concentrated load (kip): "))

    # Calculate support reactions
    reaction_a = load / 2
    reaction_b = load / 2

    # Calculate maximum shear and moment
    max_shear = load / 2
    max_moment = (load * length) / 4

    print("\n--- Calculation Results ---")
    print(f"Reaction A: {reaction_a:.2f} kip")
    print(f"Reaction B: {reaction_b:.2f} kip")
    print(f"Maximum Shear: {max_shear:.2f} kip")
    print(f"Maximum Moment: {max_moment:.2f} kip-ft")


def distributed_load():
    print("\n--- Uniformly Distributed Load ---")

    length = float(input("Enter beam length (ft): "))
    load = float(input("Enter distributed load (kip/ft): "))

    # Calculate support reactions
    reaction_a = (load * length) / 2
    reaction_b = (load * length) / 2

    # Calculate maximum shear and moment
    max_shear = (load * length) / 2
    max_moment = (load * length ** 2) / 8

    print("\n--- Calculation Results ---")
    print(f"Reaction A: {reaction_a:.2f} kip")
    print(f"Reaction B: {reaction_b:.2f} kip")
    print(f"Maximum Shear: {max_shear:.2f} kip")
    print(f"Maximum Moment: {max_moment:.2f} kip-ft")


def main():
    while True:
        print("\n--- Structural Beam Calculator ---")
        print("1. Concentrated Load at Midspan")
        print("2. Uniformly Distributed Load")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            point_load()

        elif choice == "2":
            distributed_load()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
