from product import Product
from cart import Cart
from catalog import Catalog


# === Инициализация ===
catalog = Catalog()
cart = Cart()

catalog.add_product(Product(name="Кофе", price=250, product_id=1, category="напитки", weight=0.2, description="Ароматный кофе"))
catalog.add_product(Product(name="Чай", price=180, product_id=2, category="напитки", weight=0.15, description="Зелёный чай"))
catalog.add_product(Product(name="Торт", price=400, product_id=3, category="выпечка", weight=0.8, description="Шоколадный торт"))
catalog.add_product(Product(name="Печенье", price=150, product_id=4, category="выпечка", weight=0.3, description="Сдобное печенье"))


# === Функции меню ===
def show_catalog():
    print("\n=== Каталог товаров ===")
    for p in catalog.get_all():
        print(f"{p.product_id}. {p.name} | {p.category} | {p.price} ₽ | {p.weight} кг | {p.description}")


def add_to_cart():
    pid = input("Введите ID товара для добавления в корзину: ").strip()
    try:
        pid = int(pid)
    except ValueError:
        print("Пожалуйста, введите число (ID товара).")
        return

    product = next((p for p in catalog.get_all() if p.product_id == pid), None)
    if product:
        cart.add_product(product)
        print(f"Товар '{product.name}' добавлен в корзину.")
    else:
        print("Товар с таким ID не найден.")


def remove_from_cart():
    pid_or_name = input("Введите ID (число) или название товара для удаления из корзины: ").strip()
    if pid_or_name.isdigit():
        identifier = int(pid_or_name)
    else:
        identifier = pid_or_name

    removed = cart.remove_product(identifier)
    if removed:
        print(f"Товар '{pid_or_name}' удалён из корзины.")
    else:
        print("Товар не найден в корзине.")


def show_cart():
    if not cart.items:
        print("Корзина пуста.")
        return

    print("\n=== Содержимое корзины ===")
    for p in cart.items:
        print(f"{p.name} | {p.category} | {p.weight} кг | {p.price} ₽")

    total = cart.total_price()
    if cart.discount_percent > 0:
        base = sum(item.price for item in cart.items)
        print(f"Стоимость без скидки: {base:.2f} ₽")
        print(f"Итого со скидкой {cart.discount_percent}%: {total:.2f} ₽")
    else:
        print(f"Итого: {total:.2f} ₽")


def sort_cart():
    by = input("Сортировать по (price/weight/category): ").strip().lower()
    order = input("Порядок (asc/desc): ").strip().lower()
    algo = input("Алгоритм (bubble/insertion/quick/merge): ").strip().lower()

    ascending = (order == "asc")
    try:
        sorted_items = cart.get_sorted_items(by=by, ascending=ascending, algorithm=algo)
        print("\n--- Отсортированная корзина ---")
        for p in sorted_items:
            print(f"{p.name} | {p.category} | {p.weight} кг | {p.price} ₽")
        total = sum(item.price for item in sorted_items)
        if cart.discount_percent > 0:
            total_with_discount = cart.total_price()
            print(f"Итого со скидкой {cart.discount_percent}%: {total_with_discount:.2f} ₽")
        else:
            print(f"Итого: {total} ₽")
    except ValueError as e:
        print(e)


def set_discount():
    try:
        percent_input = input("Введите размер скидки в процентах (например, 10): ")
        percent = float(percent_input)
        cart.set_discount(percent)
        print(f"Скидка установлена: {percent}%")
    except ValueError as e:
        print(e)
    except Exception:
        print("Пожалуйста, введите корректное число от 0 до 100.")


# === Главное меню ===
while True:
    print("\n=== Магазин (меню) ===")
    print("1. Показать каталог")
    print("2. Добавить товар в корзину")
    print("3. Удалить товар из корзины")
    print("4. Показать корзину (с сортировкой)")
    print("5. Показать корзину (без сортировки)")
    print("6. Установить скидку (%)")
    print("7. Выход")

    choice = input("Выберите действие (1-7): ").strip()

    if choice == "1":
        show_catalog()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        remove_from_cart()
    elif choice == "4":
        sort_cart()
    elif choice == "5":
        show_cart()
    elif choice == "6":
        set_discount()
    elif choice == "7":
        print("До свидания!")
        break
    else:
        print("Неверная команда, попробуйте снова.")
