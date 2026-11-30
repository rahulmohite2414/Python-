import re
class RailwayReservationSystem:

    def __init__(self):
        self.train_name = "Rajdhani Express"
        self.available_seats = 5
        self.passengers = []

    def book_ticket(self, name, pnr, seat, fare):
        passenger = {"Name" : name, "PNR" : pnr, "Seat" :seat, "Fare" : fare}
        self.passengers.append(passenger)

    def validate_ticket(self, pnr, seat):
        pnr_pattern = r'^\d{8}$'
        seat_pattern = r'^[A-Z][0-9]{1,2}$'

        pnr_valid = re.fullmatch(pnr_pattern, pnr)
        seat_valid = re.fullmatch(seat_pattern, seat)

        return pnr_valid and seat_valid

    def allocated_seat(self):
        if self.available_seats > 0:
            self.available_seats -=1

            return "Seat Allocated"
        
        return "No Seat Available"

system = RailwayReservationSystem()

system.book_ticket(

    "Rahul Sharma",
    "43821756",
    "A1",
    1200
)

system.book_ticket(
    "Priya Singh",
    "67934521",
    "A2",
    1200
)

for passenger in system.passengers:

   result = system.validate_ticket(
       passenger["PNR"],
       passenger["Seat"])

   print(
       passenger["Name"],
       "-",
       result)

for passenger in system.passengers:

    print(
        passenger["Name"],
            "-",
                system.allocated_seat())

print(
    "Available Seats :",
    system.available_seats)

for passenger in system.passengers:

    print("=" * 40)

    print("Passenger :", passenger["Name"])
    print("PNR       :", passenger["PNR"])
    print("Seat      :", passenger["Seat"])
    print("Fare      :", passenger["Fare"])

    print("=" * 40)


    print("\nBooking Summary")
    print("-" * 30)

    print(
        "Total passenger :",
        len(system.passengers))

    print(
        "Available Seats : ",
        system.available_seats)

    if system.available_seats > 0:
        print("Reservation Status  : Open")
    else:
        print("Reservaion Status : Full")


        

    