from sqlmodel import Field, Session, SQLModel, create_engine, select
from model import bikeRide


def main():
    print("Hello from biking-miles!")

    engine = create_engine("sqlite:///biking_miles.db")

    with Session(engine) as session:
        statement = select(bikeRide).order_by(bikeRide.rideyear, bikeRide.ridemonth, bikeRide.rideday)
        results = session.exec(statement)
        #        printFormat = "{4d}-{2d}-{2d} {}"
        for ride in results:
            #            print(f"{ride.rideyear}-{ride.ridemonth}-{ride.rideday} {ride.bike}, {ride.distance} miles, {ride.elapsedtimehours}:{ride.elapsedtimeminutes}")
            print("{}-{:02d}-{:02d} {:<10} {:4.1f} miles {:3d} feet {:0d}:{:02d}"
                  .format(ride.rideyear,ride.ridemonth,ride.rideday,ride.bike,ride.distance,ride.elevation, ride.elapsedtimehours, ride.elapsedtimeminutes ))

if __name__ == "__main__":
    main()
