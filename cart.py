class Cart:
    def __init__(self):
        # Пустой список для товаров
        self.items = []

    def add_product(self, product):
        """Добавляет товар в корзину"""
        self.items.append(product)

    def total_price(self):
        """Считает общую сумму корзины"""
        return sum(item.price for item in self.items)

    def __len__(self):
        """Чтобы можно было писать len(cart) и получать количество товаров"""
        return len(self.items)

    def __str__(self):
        if not self.items:
            return "Корзина пуста"
        lines = [f"{p.name} — {p.price} ₽" for p in self.items]
        total = self.total_price()
        return "Корзина:\n" + "\n".join(lines) + f"\nИтого: {total} ₽"
