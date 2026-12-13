from routes import TRAINS, CLASSES
def calculate_slab_fare(distance):
    fare = 100.0
    if distance <= 100:
        fare = fare + (distance * 1.0)
    elif distance <= 300:
        fare = fare + (100 * 1.0)
        fare = fare + ((distance - 100) * 0.8)
    else:
        fare = fare + (100 * 1.0)
        fare = fare + (200 * 0.8)
        fare = fare + ((distance - 300) * 0.6)
    return fare
def calculate_passenger_fare(distance, train_type, travel_class, age, baggage_kg):
    step1 = calculate_slab_fare(distance)
    if age > 60:
        step2 = step1 * 0.6
    else:
        step2 = step1
    step3 = step2 * TRAINS[train_type]["multiplier"]
    step4 = step3 * CLASSES[travel_class]["multiplier"]
    allowance = CLASSES[travel_class]["allowance"]
    if baggage_kg > allowance:
        excess_kg = baggage_kg - allowance
    else:
        excess_kg = 0.0
    excess_fee = excess_kg * 15.0
    step5 = step4 + excess_fee
    surcharge = TRAINS[train_type]["surcharge"]
    step6 = step5 + surcharge
    return {
        "slab_fare": step1,
        "after_senior_discount": step2,
        "after_train_premium": step3,
        "after_class_premium": step4,
        "excess_baggage_kg": excess_kg,
        "excess_baggage_fee": excess_fee,
        "flat_surcharge": surcharge,
        "total_fare": step6,
    }
def apply_promo_code(subtotal, promo_code):
    if not promo_code:
        return subtotal, 0.0, False, None
    cleaned = promo_code.strip().upper()
    match cleaned:
        case "ADG20":
            discount = subtotal * 0.20
            final_total = subtotal - discount
            if final_total < 0:
                final_total = 0.0
            return final_total, discount, True, cleaned
        case "WINTER500":
            discount = 500.0
            if subtotal < 500.0:
                discount = subtotal
            final_total = subtotal - discount
            if final_total < 0:
                final_total = 0.0
            return final_total, discount, True, cleaned
        case _:
            return subtotal, 0.0, False, cleaned