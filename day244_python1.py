from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int

item = Product("Keyboard", 1200, 2)

print(item)
