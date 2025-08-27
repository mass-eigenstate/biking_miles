from sqlmodel import Field, Session, SQLModel, create_engine
from model import bikeRide, ride1, ride2 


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
