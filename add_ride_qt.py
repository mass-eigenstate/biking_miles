
from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit
from sqlmodel import Field, Session, SQLModel, create_engine, select
from datetime import date
from model import bikeRide


today: date = date.today()
 
defaultRide : bikeRide(bike="TrekFX2",
                       rider="Mike",
                       rideyear=today.year,
                       ridemonth=today.month,
                       rideday=today.day,
                       startpoint="Home",
                       elevation=None,
                       distance=0,
                       elapsedtimehours=0,
                       elapsedtimeminutes=0
                       ) 

class addRideWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Add a ride")

        bikeLabel = QLabel("Bike ridden:")
        self.bikeinp = QLineEdit("TrekFX2")
        self.bikeinp.editing_finished.connect("self.editing_finished")


def editing_finished(self):
    bike = self.bikeinp.text()
    if (bike == ""):
        bike = "TrekFX2"




def input_ride() -> bikeRide:
    ridedate: list[int] = [0, 0, 0]
    prompts = [ 
        f"Year of the ride as an integer (default:",
        f"Month of the ride as an integer  (default:",
        f"Day of the ride as an integer (default:"
    ]

    bike: str = input("Which bike (default: TrekFX2)?")
    if bike == "":
        bike = "TrekFX2"

    rider: str = input("Who rode (default=Mike)?")
    if rider == "":
        rider = "Mike"

    sp: str = input("Stsarting point (default=Home)?")
    if sp == "":
        sp = "Home"
    #
    # Use today as the default date.
    #
    today: date = date.today()
    ridedate = [today.year, today.month, today.day]
    for i in range(3):
        prompt = prompts[i] + str(ridedate[i]) + ")? "
        inp: str = input(prompt)
        if inp != "":
            ridedate[i] = int(inp)

    #
    # Get elevation, distance and time
    #
    elevation: int | None = None

    inp = input(f"Elevation of the ride in feet. (default: None)?")
    if inp != "":
        elevation = int(inp)
    
    distance: float = 0.0
    inp = input(f"Distance of the ride in miles. (default: 0.0)?")
    if inp != "":
        distance = float(inp)
    
    hours: int = 0
    minutes: int = 0
    inp = input(f"Hour of elapsed time (default: 0)?")
    if inp != "":
        hours = int(inp)
    inp = input(f"Minutes of elapsed time (default: 0)?")
    if inp != "":
        minutes = int(inp)

    ride: bikeRide = bikeRide(
        bike=bike,
        rider=rider,
        rideyear=ridedate[0],
        ridemonth=ridedate[1],
        rideday=ridedate[2],
        startpoint=sp,
        elevation=elevation,
        distance=distance,
        elapsedtimehours=hours,
        elapsedtimeminutes=minutes,
    )
    return ride


def main():
    print("Hello from biking-miles!")

    engine = create_engine("sqlite:///biking_miles.db")
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        while True:
            new_ride: bikeRide = input_ride()
            session.add(new_ride)
            another = input("Input another ride(Y/N)? ")
            if another == "N":
                break

        session.commit()

    with Session(engine) as session:
        statement = select(bikeRide)
        results = session.exec(statement)

        for ride in results:
            print(ride)




if __name__ == "__main__":
    main()
