ROUTES = {
    ("New Delhi", "Mumbai"): 1460, 
    ("New Delhi", "Kolkata"): 1525, 
    ("New Delhi", "Mumbai"): 2200, 
    ("New Delhi", "Hyderabad"): 1670, 
    ("Mumbai", "Kokata"): 1970, 
    ("Mumbai", "Chennai"): 1300, 
    ("Mumbai", "Hyderabad"): 711, 
    ("Kokata", "Chennai"): 1200, 
    ("Kolkata", "Hyderabad"): 1600, 
    ("Chennai", "Hyderabad"): 633
}
TRAINS = {
    "Superfast": {"speed": 120, "multiplier": 1.50, "surcharge": 100},
    "Express": {"speed": 110, "multiplier": 1.25, "surcharge": 50},
    "Fast Passenger": {"speed": 90, "multiplier": 1.00, "surcharge": 0},
}
CLASSES = {
    "Sleeper": {"multiplier": 1.0, "allowance": 20},
    "AC 3-Tier": {"multiplier": 1.5, "allowance": 30},
    "AC 2-Tier": {"multiplier": 2.0, "allowance": 40},
}
def get_cities():
    cities = set()
    for a, b in ROUTES:
        cities.add(a)
        cities.add(b)
    return sorted(cities)
def get_distance(origin, destination):
    if origin == destination:
        return None
    if (origin, destination) in ROUTES:
        return ROUTES[(origin, destination)]
    if (destination, origin) in ROUTES:
        return ROUTES[(destination, origin)]
    return None
def calculate_travel_time(distance, train_type):
    speed = TRAINS[train_type]["speed"]
    return distance / speed
