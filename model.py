from sqlmodel import SQLModel, Field


#
#  Define a table for storing the info about a bike ride.
#
class bikeRide(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    bike: str
    rider: str                                  # rider's name
    startpoint: str
    rideyear: int
    ridemonth: int
    rideday: int
    elapsedtimehours: int
    elapsedtimeminutes: int
    elevation: int | None = Field(default=None) # in feet unless it was not recorded
    distance: float                             # in miles


#
#  Two examples of bike rides
#
ride1: bikeRide = bikeRide(
    bike="Salsa",
    rider="Mike",
    startpoint="Home",
    rideyear=2025,
    ridemonth=7,
    rideday=15,
    elapsedtimehours=1,
    elapsedtimeminutes=16,
    elevation=285,
    distance=15.3,
)
ride2: bikeRide = bikeRide(
    bike="Salsa",
    rider="Mike",
    startpoint="Home",
    rideyear=2025,
    ridemonth=7,
    rideday=14,
    elapsedtimehours=1,
    elapsedtimeminutes=17,
    elevation=315,
    distance=15.2,
)
