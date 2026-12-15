# adg-railway-booking
## Railway Ticket Booking System

A command-line Python application for selecting routes, train types, and travel classes, calculating fares (including slab distance, senior citizen discounts, baggage fees, surcharges, and promo codes), and printing a booking summary.

### Project Structure

- `routes.py` — Route distances, train and class data, and route/time helper functions.
- `fare.py` — Distance slab fare calculation, passenger fare breakdown, and promo code logic.
- `main.py` — Interactive CLI prompts, input validation, and booking summary output.

### Requirements

- Python 3.10 or newer (uses `match`/`case` for promo code handling).

### How to Run

```bash
python main.py
