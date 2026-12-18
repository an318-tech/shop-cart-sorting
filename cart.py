from sorting import bubble_sort, insertion_sort, quick_sort, merge_sort

class Cart:
    def __init__(self):
        # Пустой список для товаров
        self.items = []

    def add_product(self, product):
        """Добавляет товар в корзину"""
        self.items.append(product)

    def remove_product(self, name):
        for i, p in enumerate(self.items):
            if p.name == name:
                self.items.pop(i)
                return True
        return False

    def total_price(self):
        """Считает общую сумму корзины"""
        return sum(item.price for item in self.items)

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



