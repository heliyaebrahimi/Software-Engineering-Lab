from datetime import datetime
import math



ENTRY_FEE = 20000      
HOURLY_FEE = 10000      
DISCOUNT_RATE = 0.20   


parked_cars = {}


def read_datetime(message):
    """تاریخ و ساعت را با قالب مشخص از کاربر دریافت می‌کند."""
    while True:
        value = input(message)
        try:
            return datetime.strptime(value, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid format. Example: 2026-12-19 14:30")


def register_car():
    plate = input("Enter car plate number: ").strip()

    if plate in parked_cars:
        print("This car is already registered.")
        return

    entry_time = read_datetime("Enter entry date and time (YYYY-MM-DD HH:MM): ")
    parked_cars[plate] = entry_time

    print("Car registered successfully.")


def remove_car():
    plate = input("Enter car plate number: ").strip()

    if plate not in parked_cars:
        print("Car was not found in the parking lot.")
        return

    entry_time = parked_cars[plate]
    exit_time = read_datetime("Enter exit date and time (YYYY-MM-DD HH:MM): ")

    if exit_time <= entry_time:
        print("Exit time must be after entry time.")
        return

    duration_seconds = (exit_time - entry_time).total_seconds()
    duration_hours = duration_seconds / 3600

   
    billed_hours = math.ceil(duration_hours)

    total_price = ENTRY_FEE + (billed_hours * HOURLY_FEE)

    if duration_hours > 8:
        discount = total_price * DISCOUNT_RATE
        total_price -= discount
    else:
        discount = 0

    print("\n===== Parking Bill =====")
    print("Plate number:", plate)
    print("Entry time:", entry_time)
    print("Exit time:", exit_time)
    print(f"Parking duration: {duration_hours:.2f} hours")
    print("Billed hours:", billed_hours)
    print(f"Entry fee: {ENTRY_FEE:,} Toman")
    print(f"Hourly fee: {billed_hours * HOURLY_FEE:,} Toman")
    print(f"Discount: {discount:,.0f} Toman")
    print(f"Final amount: {total_price:,.0f} Toman")

  
    del parked_cars[plate]


def show_parked_cars():
    if len(parked_cars) == 0:
        print("The parking lot is empty.")
        return

    print("\nCurrently parked cars:")
    for plate, entry_time in parked_cars.items():
        print(f"Plate: {plate} | Entry: {entry_time}")


while True:
    print("\n===== Parking Management =====")
    print("1. Register a new car")
    print("2. Exit a car and calculate fee")
    print("3. Show parked cars")
    print("4. Exit program")

    choice = input("Choose an option: ")

    if choice == "1":
        register_car()

    elif choice == "2":
        remove_car()

    elif choice == "3":
        show_parked_cars()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1 to 4.")
