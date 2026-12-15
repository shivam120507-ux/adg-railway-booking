from routes import TRAINS, CLASSES, get_cities, get_distance, calculate_travel_time
from fare import calculate_passenger_fare, apply_promo_code
def prompt_int(message, min_val=None, max_val=None, allow_zero=False):
    while True:
        raw = input(message).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if not allow_zero and value <= 0:
            print("Value must be greater than zero.")
            continue
        if allow_zero and value < 0:
            print("Value cannot be negative.")
            continue
        if min_val is not None and value < min_val:
            print(f"Please choose a number at least {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Please choose a number up to {max_val}.")
            continue
        return value
def prompt_float(message, min_val=None, allow_zero=False):
    while True:
        raw = input(message).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if not allow_zero and value <= 0:
            print("Value must be greater than zero.")
            continue
        if allow_zero and value < 0:
            print("Value cannot be negative.")
            continue
        if min_val is not None and value < min_val:
            print(f"Please enter a number at least {min_val}.")
            continue
        return value
def prompt_choice(title, options):
    print(f"\n{title}")
    for idx, item in enumerate(options, start=1):
        print(f"{idx}. {item}")
    choice = prompt_int("Select an option number: ", min_val=1, max_val=len(options))
    return options[choice - 1]
def main():
    print("=== Railway Ticket Booking System ===")
    cities = get_cities()
    while True:
        origin = prompt_choice("Select Origin City", cities)
        destination = prompt_choice("Select Destination City", cities)
        distance = get_distance(origin, destination)
        if distance is not None:
            break
        print("Invalid city pair or same origin and destination. Please choose different valid cities.")
    train_type = prompt_choice("Select Train Type", list(TRAINS.keys()))
    travel_class = prompt_choice("Select Travel Class", list(CLASSES.keys()))
    travel_hours = calculate_travel_time(distance, train_type)
    passenger_count = prompt_int("\nEnter number of passengers: ", min_val=1)
    passengers = []
    subtotal = 0.0
    for i in range(1, passenger_count + 1):
        print(f"\n--- Passenger {i} ---")
        age = prompt_int("Enter age: ", min_val=1)
        baggage_kg = prompt_float("Enter baggage weight in kg: ", allow_zero=False)
        breakdown = calculate_passenger_fare(distance, train_type, travel_class, age, baggage_kg)
        subtotal += breakdown["total_fare"]
        passengers.append((i, age, baggage_kg, breakdown))
    promo_input = input("\nEnter promo code (optional, press Enter to skip): ").strip()
    final_total, discount_amount, applied, code_used = apply_promo_code(subtotal, promo_input)
    if promo_input and not applied:
        print(f"Promo code '{code_used}' is invalid. Proceeding without promo discount.")
    elif applied:
        print(f"Promo code '{code_used}' applied! You saved INR {discount_amount:.2f}.")
    print("\n=== Booking Summary ===")
    print(f"Route: {origin} -> {destination} ({distance} km)")
    print(f"Train Type: {train_type} | Class: {travel_class}")
    print(f"Estimated Travel Time: {travel_hours:.2f} hours")
    for idx, age, baggage_kg, b in passengers:
        if age > 60:
            senior_discount_applied = "Yes"
        else:
            senior_discount_applied = "No"
        print(
            f"Passenger {idx} (Age: {age}, Baggage: {baggage_kg:.2f} kg) -> "
            f"Fare: INR {b['total_fare']:.2f} "
            f"(Senior discount applied: {senior_discount_applied}, "
            f"Excess baggage fee: INR {b['excess_baggage_fee']:.2f}, "
            f"Surcharge: INR {b['flat_surcharge']:.2f})"
        )
    print(f"Subtotal: INR {subtotal:.2f}")
    if applied:
        print(f"Promo Discount ({code_used}): -INR {discount_amount:.2f}")
    print(f"Final Payable Amount: INR {final_total:.2f}")
if __name__ == "__main__":
    main()