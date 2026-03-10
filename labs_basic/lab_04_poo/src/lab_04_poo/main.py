from dataclasses import dataclass

from pydantic import BaseModel


@dataclass
class Order:

    id: int
    product: str
    quantity: int
    price: float

    @property
    def total(self) -> float:
        return self.quantity * self.price


class OrderIn(BaseModel):

    product: str
    quantity: int
    price: float


class OrderOut(BaseModel):

    product: str
    quantity: int
    price: float
    total: float


def to_order_out(order: Order) -> OrderOut:

    return OrderOut(
        product=order.product,
        quantity=order.quantity,
        price=order.price,
        total=order.total,
    )


def main() -> None:

    order_in = OrderIn(product="Laptop", quantity=2, price=1000)

    order = Order(1, order_in.product, order_in.quantity, order_in.price)

    order_out = to_order_out(order)

    print(order_out)


if __name__ == "__main__":
    main()
