from sqlmodel import Field, Session, SQLModel, create_engine
from datetime import date
from model import bikeRide


def input_ride() -> bikeRide:
    ridedate: list[int] = [0, 0, 0]
    prompts = (
        f"Year of the ride as an integer (default: {ridedate[0]}?",
        f"Month of the ride as an integer  (default: {ridedate[1]}?",
        f"day of the ride as an integer (default: {ridedate[2]}?",
    )

    bike: str = input("Which bike (default: TrekFX2)?")
    if bike == "":
        bike = "TrekFX2"

    rider: str = input("Who rode (default=Mike)?")
    if rider == "":
        rider = "Mike"

    sp: str = input("Starting point (default=Home)?")
    if sp == "":
        sp = "Home"
    #
    # Use today as the default date.
    #
    today: date = date.today()
    ridedate = [today.year, today.month, today.day]
    for _ in range(3):
        inp: str = input(prompts[_])
        if inp != "":
            ridedate[_] = int(inp)
    #
    # Get elevation, distance and time
    #
    elevation: int = 0
    inp = input(f"Elevation of the ride in feet. (default: 0)?")
    if inp == "":
        elevation = int(inp)
    distance: float = 0.0
    inp = input(f"Distance of the ride in miles. (default: 0.0)?")
    if inp == "":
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
        print("Adding ride1.")
        session.add(ride1)
        print("Adding ride2.")
        session.add(ride2)

        session.commit()


if __name__ == "__main__":
    main()
