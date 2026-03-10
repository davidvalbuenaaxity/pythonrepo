from sqlalchemy.orm import Session

from .models import Order, OrderItem, User


def create_user(db: Session, name: str) -> User:

    user = User(name=name)

    db.add(user)

    db.commit()

    db.refresh(user)

    return user


def create_order(db: Session, user_id: int) -> Order:

    order = Order(user_id=user_id)

    db.add(order)

    db.commit()

    db.refresh(order)

    return order


def add_item(db: Session, order_id: int, product: str, quantity: int):

    item = OrderItem(
        order_id=order_id,
        product=product,
        quantity=quantity,
    )

    db.add(item)

    db.commit()

    return item
