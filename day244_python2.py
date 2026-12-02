from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int

    def total_value(self):
        return self.price * self.quantity

item = Product("Mouse", 500, 3)

print("Total:", item.total_value())
