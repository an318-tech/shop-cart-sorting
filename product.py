class Product:
    def __init__(self, product_id, name, category, price, weight, description=""):
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        if weight < 0:
            raise ValueError("Вес не может быть отрицательным")

        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.weight = weight
        self.description = description

    def __str__(self):
        return f"{self.name} ({self.category}) — {self.price} ₽, {self.weight} г"
