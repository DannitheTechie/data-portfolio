"""Cruise reservation system for Duke's Destinations, a fictional travel agency.

Shows classes and encapsulation, stack / queue / priority-queue boarding,
file output and exception handling.
"""


class Cruise:
    def __init__(self, first_name, middle_name, last_name, departure_port,
                 destination_ports, ship, cabin_class, cabin_number,
                 departure_date, departure_time, return_date, return_time,
                 cost, payment_method, num_excursions):
        self._first_name = first_name
        self._middle_name = middle_name
        self._last_name = last_name
        self._departure_port = departure_port
        self._destination_ports = destination_ports
        self._ship = ship
        self._cabin_class = cabin_class
        self._cabin_number = cabin_number
        self._departure_date = departure_date
        self._departure_time = departure_time
        self._return_date = return_date
        self._return_time = return_time
        self._cost = cost
        self._payment_method = payment_method
        self._num_excursions = num_excursions

    def get_first_name(self):
        return self._first_name

    def get_last_name(self):
        return self._last_name

    def get_full_name(self):
        parts = [self._first_name, self._middle_name, self._last_name]
        return " ".join(p for p in parts if p)

    def get_departure_port(self):
        return self._departure_port

    def get_cabin_class(self):
        return self._cabin_class

    def get_cost(self):
        return self._cost

    def set_cabin_class(self, value):
        self._cabin_class = value

    def set_cost(self, value):
        self._cost = value

    def build_ticket(self):
        line = "=" * 60 + "\n"
        return (line + "  PASSENGER TICKET & BAGGAGE CHECK\n" + line
                + "  PASSENGER NAME : " + self.get_full_name() + "\n"
                + "  ORIGIN SEAPORT : " + self._departure_port + "\n"
                + "  DESTINATIONS   : " + ", ".join(self._destination_ports) + "\n"
                + "  SHIP           : " + self._ship + "\n"
                + "  CABIN          : " + self._cabin_number + " (" + self._cabin_class + ")\n"
                + line
                + "  DEPARTURE      : " + self._departure_date + " at " + self._departure_time + "\n"
                + "  RETURN         : " + self._return_date + " at " + self._return_time + "\n"
                + line
                + "  EXCURSIONS     : " + str(self._num_excursions) + "\n"
                + "  COST           : $" + str(self._cost) + "\n"
                + "  PAYMENT METHOD : " + self._payment_method + "\n" + line)

    def display(self):
        print(self.build_ticket())

    def print_to_file(self):
        filename = "ticket_" + self._first_name + "_" + self._last_name + ".txt"
        with open(filename, "w") as file:
            file.write(self.build_ticket())
        print("Ticket saved to " + filename)


cruise_list = []

BASE_COST = {"first class": 2500, "business": 1200, "economy": 500}
BOARDING_PRIORITY = {"first class": 1, "business": 2, "economy": 3}


def book_cruise():
    print("\n--- Book New Cruise ---")
    ship = input("Ship name: ")
    departure_port = input("Departure port: ")

    num_dest = int(input("How many destination ports (1-4)? "))
    if not 1 <= num_dest <= 4:
        print("A cruise needs 1 to 4 destination ports.")
        return
    destination_ports = [input("  Destination port " + str(i + 1) + ": ")
                         for i in range(num_dest)]

    departure_date = input("Departure sail date (MM/DD/YYYY): ")
    departure_time = input("Departure sail time (HH:MM): ")
    return_date = input("Return sail date (MM/DD/YYYY): ")
    return_time = input("Return sail time (HH:MM): ")
    payment_method = input("Payment method (Credit, Debit, Cash): ")
    num_tickets = int(input("Number of tickets to book: "))

    for i in range(num_tickets):
        print("\n  Passenger " + str(i + 1) + " of " + str(num_tickets))
        first = input("    First name: ")
        middle = input("    Middle name (press enter to skip): ")
        last = input("    Last name: ")
        cabin_class = input("    Cabin class (First Class, Business, Economy): ")
        cabin_number = input("    Cabin number: ")
        num_excursions = int(input("    Number of excursions planned: "))

        cost = (BASE_COST.get(cabin_class.lower(), BASE_COST["economy"])
                + len(destination_ports) * 150 + num_excursions * 75)

        cruise_list.append(Cruise(first, middle, last, departure_port,
                                  destination_ports, ship, cabin_class,
                                  cabin_number, departure_date, departure_time,
                                  return_date, return_time, cost,
                                  payment_method, num_excursions))
        print("    Ticket cost: $" + str(cost))

    print("\n" + str(num_tickets) + " ticket(s) booked successfully.")


def ask_for_passenger():
    """Return the bookings that match a name the user types."""
    if not cruise_list:
        print("No cruises have been booked yet.")
        return []
    name = input("Enter passenger full name: ")
    matches = [c for c in cruise_list if c.get_full_name().lower() == name.lower()]
    if not matches:
        print("No cruise found for " + name + ".")
    return matches


def passengers_for_port():
    if not cruise_list:
        print("No cruises booked yet.")
        return []
    port = input("Enter departure port: ")
    found = [c for c in cruise_list if c.get_departure_port().lower() == port.lower()]
    if not found:
        print("No passengers found for port " + port + ".")
    return found


def board_via_stack():
    """Last in, first out."""
    stack = passengers_for_port()
    position = 1
    while stack:
        print("  " + str(position) + ". " + stack.pop().get_full_name())
        position += 1


def board_via_queue():
    """First in, first out."""
    queue = passengers_for_port()
    position = 1
    while queue:
        print("  " + str(position) + ". " + queue.pop(0).get_full_name())
        position += 1


def board_via_priority_queue():
    """First Class boards before Business, then Economy."""
    ordered = sorted(passengers_for_port(),
                     key=lambda c: BOARDING_PRIORITY.get(c.get_cabin_class().lower(), 3))
    for position, c in enumerate(ordered, start=1):
        print("  " + str(position) + ". " + c.get_full_name() + " (" + c.get_cabin_class() + ")")


def save_all_bookings():
    if not cruise_list:
        print("No cruises to save.")
        return
    with open("all_bookings.txt", "w") as file:
        file.write("DUKE'S DESTINATIONS - ALL BOOKINGS\n\n")
        for c in cruise_list:
            file.write(c.build_ticket() + "\n")
    print("All bookings saved to all_bookings.txt")


def main():
    actions = {
        "1": ("Book new cruise", book_cruise),
        "2": ("Display cruise", lambda: [c.display() for c in ask_for_passenger()]),
        "3": ("Print cruise", lambda: [c.print_to_file() for c in ask_for_passenger()]),
        "4": ("Board via Stack", board_via_stack),
        "5": ("Board via Queue", board_via_queue),
        "6": ("Board via Priority Queue", board_via_priority_queue),
        "7": ("Save all bookings to file", save_all_bookings),
    }
    while True:
        print("\nDuke's Destinations | Cruise Reservation")
        for key, (label, _) in actions.items():
            print("  " + key + ". " + label)
        print("  8. Exit")
        try:
            choice = input("Choose an option (1-8): ")
            if choice == "8":
                print("\nThank you for choosing Duke's Destinations!")
                break
            if choice in actions:
                actions[choice][1]()
            else:
                print("Invalid option. Please choose 1-8.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except OSError as e:
            print("Could not write the file: " + str(e))


if __name__ == "__main__":
    main()
