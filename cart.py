from sorting import bubble_sort, insertion_sort, quick_sort, merge_sort

class Cart:
    def __init__(self):
        self.items = []
        self.discount_percent = 0

    def set_discount(self, percent):
        """Устанавливает скидку в процентах (0–100)"""
        if 0 <= percent <= 100:
            self.discount_percent = percent
        else:
            raise ValueError("Скидка должна быть от 0 до 100.")


    def add_product(self, product):
        """Добавляет товар в корзину"""
        self.items.append(product)

    def remove_product(self, identifier):
        """
        Удаляет товар из корзины.
        identifier может быть либо названием (str), либо ID (int).
        Возвращает True, если товар удалён, иначе False.
        """
        for i, item in enumerate(self.items):
            # Если передали число — ищем по product_id
            if isinstance(identifier, int) and item.product_id == identifier:
                self.items.pop(i)
                return True
            # Если строку — ищем по name
            elif isinstance(identifier, str) and item.name == identifier:
                self.items.pop(i)
                return True
        return False


    def total_price(self):
        base = sum(item.price for item in self.items)
        discount = base * (self.discount_percent / 100)
        return base - discount

    def get_sorted_items(self, by="price", ascending=True, algorithm="bubble"):

        if algorithm == "bubble":
            sort_func = bubble_sort
        elif algorithm == "insertion":
            sort_func = insertion_sort
        elif algorithm == "quick":
            sort_func = quick_sort
        elif algorithm == "merge":
            sort_func = merge_sort
        else:
            raise ValueError("Неизвестный алгоритм. Допустимые: bubble, insertion, quick, merge")

        # Выбираем ключ сортировки
        if by == "price":
            key_func = lambda p: p.price
        elif by == "weight":
            key_func = lambda p: p.weight
        elif by == "category":
            key_func = lambda p: p.category
        else:
            raise ValueError("Неизвестный критерий сортировки. Допустимые: price, weight, category")

        return sort_func(self.items, key=key_func, reverse=not ascending)


    def __len__(self):
        """Чтобы можно было писать len(cart) и получать количество товаров"""
        return len(self.items)

    def __str__(self):
        sorted_items = self.get_sorted_items(by="price", ascending=True, algorithm="bubble")
        if not sorted_items:
            return "Корзина пуста"
        lines = [
            f"{p.name} | категория: {p.category} | вес: {p.weight} кг | цена: {p.price} ₽"
            for p in sorted_items
        ]
        total = sum(item.price for item in sorted_items)
        return "Корзина (отсортировано по цене, bubble sort):\n" + "\n".join(lines) + f"\nИтого: {total} ₽"



