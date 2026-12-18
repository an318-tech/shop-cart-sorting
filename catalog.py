class Catalog:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Добавляет товар в каталог"""
        self.products.append(product)

    def edit_product(self, product_id, **kwargs):
        """Редактирует товар по product_id"""
        for p in self.products:
            if p.product_id == product_id:
                for key, value in kwargs.items():
                    if hasattr(p, key):
                        setattr(p, key, value)
                    return True
        return False

    def get_all(self):
        """Возвращает все товары каталога"""
        return self.products
    