#Q1. Movie Ticket Booking System 

"""Create a Python program for a movie ticket booking system.
1. Accept the following details from the user:
2. Calculate and display the total ticket cost.
3. Handle the following errors using exception handling:"""

import threading

def booking():

    try:
        # Customer Name
        name = input("Enter Customer Name: ")

        if name.strip() == "":
            raise ValueError("Customer name cannot be empty!")

        # Number of Tickets
        tickets = int(input("Enter Number of Tickets: "))

        if tickets <= 0:
            raise ValueError("Tickets must be greater than 0!")

        # Ticket Price
        price = float(input("Enter Ticket Price: "))

        if price <= 0:
            raise ValueError("Ticket price must be greater than 0!")

        # Calculate Total
        total = tickets * price

        print("\n--- Movie Ticket Booking ---")
        print("Customer Name:", name)
        print("Number of Tickets:", tickets)
        print("Ticket Price:", price)
        print("Total Cost:", total)

    except ValueError as e:
        print("Value Error:", e)

    except TypeError:
        print("Invalid Input Type!")

    except Exception as e:
        print("Unexpected Error:", e)

    finally:
        print("Booking Process Completed.")


# Create Thread
t1 = threading.Thread(target=booking)

# Start Thread
t1.start()

# Wait for Thread
t1.join()

print("Main Thread Completed.")
