def calculate_total_kg(bottles, grams_per_bottle):
    total_grams = bottles * grams_per_bottle
    return total_grams / 1000


if __name__ == "__main__":
    bottles = int(input("Number of bottles to manufacture: "))
    grams_per_bottle = float(input("Raw material per bottle (in grams): "))

    total_kg = calculate_total_kg(bottles, grams_per_bottle)

    print("\n--- Raw Material Summary ---")
    print("Number of Bottles:", bottles)
    print("Raw Material per Bottle (g):", grams_per_bottle)
    print("Total Raw Material Required (kg):", total_kg)