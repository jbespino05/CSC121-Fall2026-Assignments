
# Structural Beam Calculator
# Commit 2: FEATURE_EXPANSION

from pathlib import Path
import sqlite3
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import math

folder = Path(__file__).resolve().parent
database = folder / "beam_calculations.db"


# Create the database
def initialize_database():
    with sqlite3.connect(database) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS calculations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                load_type TEXT,
                length REAL,
                load REAL,
                reaction_a REAL,
                reaction_b REAL,
                max_shear REAL,
                max_moment REAL
            )
        """)


# Save calculation results
def save_results(load_type, length, load,
                 reaction_a, reaction_b,
                 max_shear, max_moment):

    with sqlite3.connect(database) as connection:
        connection.execute("""
            INSERT INTO calculations
            (load_type, length, load, reaction_a,
             reaction_b, max_shear, max_moment)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (load_type, length, load, reaction_a,
              reaction_b, max_shear, max_moment))

    print("Calculation saved to database!")


# Generate shear and moment diagrams
def generate_diagrams(load_type, length, load):

    if load_type == "Point Load":
        x = np.array([0, length / 2,
                      length / 2, length])

        shear = np.array([load / 2, load / 2,
                          -load / 2, -load / 2])

        moment = np.array([0, load * length / 4,
                           load * length / 4, 0])

    else:
        x = np.linspace(0, length, 200)

        shear = (load * length / 2) - load * x

        moment = (load * length * x / 2) - (
            load * x**2 / 2
        )

    # Shear force diagram
    plt.figure(figsize=(9, 4))
    plt.plot(x, shear, color="blue")
    plt.fill_between(x, shear, 0, alpha=0.2)
    plt.axhline(0, color="black")
    plt.title("Shear Force Diagram - " + load_type)
    plt.xlabel("Beam Length (ft)")
    plt.ylabel("Shear Force (kip)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(folder / "shear_diagram.png")
    plt.close()

    # Bending moment diagram
    plt.figure(figsize=(9, 4))
    plt.plot(x, moment, color="green")
    plt.fill_between(x, moment, 0, alpha=0.2)
    plt.axhline(0, color="black")
    plt.title("Bending Moment Diagram - " + load_type)
    plt.xlabel("Beam Length (ft)")
    plt.ylabel("Bending Moment (kip-ft)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(folder / "moment_diagram.png")
    plt.close()

    print("Shear and moment diagrams generated!")


# Display calculation results
def display_results(reaction_a, reaction_b,
                    max_shear, max_moment):

    print("\n--- Calculation Results ---")
    print(f"Reaction A: {reaction_a:.2f} kip")
    print(f"Reaction B: {reaction_b:.2f} kip")
    print(f"Maximum Shear: {max_shear:.2f} kip")
    print(f"Maximum Moment: {max_moment:.2f} kip-ft")

# Validate numerical user inputs
def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value):
                print("Error: Please enter a finite number.")

            elif value <= 0:
                print("Error: Please enter a number greater than zero.")

            else:
                return value

        except ValueError:
            print("Error: Please enter a valid number.")

# Concentrated load at midspan
def point_load():
    print("\n--- Concentrated Load at Midspan ---")

    length = get_positive_number("Enter beam length (ft): ")
    load = get_positive_number("Enter concentrated load (kip): ")

    reaction_a = load / 2
    reaction_b = load / 2

    max_shear = load / 2
    max_moment = load * length / 4

    display_results(reaction_a, reaction_b,
                    max_shear, max_moment)

    save_results("Point Load", length, load,
                 reaction_a, reaction_b,
                 max_shear, max_moment)

    generate_diagrams("Point Load", length, load)


# Uniformly distributed load
def distributed_load():
    print("\n--- Uniformly Distributed Load ---")

    length = get_positive_number("Enter beam length (ft): ")
    load = get_positive_number("Enter distributed load (kip/ft): ")

    reaction_a = load * length / 2
    reaction_b = load * length / 2

    max_shear = load * length / 2
    max_moment = load * length**2 / 8

    display_results(reaction_a, reaction_b,
                    max_shear, max_moment)

    save_results("Distributed Load", length, load,
                 reaction_a, reaction_b,
                 max_shear, max_moment)

    generate_diagrams("Distributed Load", length, load)


# Retrieve previous calculations
def view_history():
    with sqlite3.connect(database) as connection:
        records = connection.execute(
            "SELECT * FROM calculations ORDER BY id"
        ).fetchall()

    print("\n--- Calculation History ---")

    if not records:
        print("No saved calculations available.")
        return

    for record in records:
        print(f"\nCalculation #{record[0]}")
        print(f"Load Type: {record[1]}")
        print(f"Beam Length: {record[2]:.2f} ft")

        unit = "kip" if record[1] == "Point Load" else "kip/ft"
        print(f"Applied Load: {record[3]:.2f} {unit}")

        display_results(record[4], record[5],
                        record[6], record[7])


# Main program
def main():
    initialize_database()

    while True:
        print("\n--- Structural Beam Calculator ---")
        print("1. Concentrated Load at Midspan")
        print("2. Uniformly Distributed Load")
        print("3. View Calculation History")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            point_load()

        elif choice == "2":
            distributed_load()

        elif choice == "3":
            view_history()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
