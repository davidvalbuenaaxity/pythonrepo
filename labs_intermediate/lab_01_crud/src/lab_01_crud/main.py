from .crud import add_item, create_order, create_user
from .database import SessionLocal, engine
from .models import Base


def main():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    user = create_user(db, "David")

    order = create_order(db, user.id)

    add_item(db, order.id, "Laptop", 1)

    add_item(db, order.id, "Mouse", 2)

    print("Datos creados correctamente")


if __name__ == "__main__":
    main()
