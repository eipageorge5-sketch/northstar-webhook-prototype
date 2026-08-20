inventory = {}


def update_inventory(product_id: str, product_name: str, quantity: int):
    inventory[product_id] = {
        "product": product_name,
        "quantity": quantity
    }

    return inventory[product_id]


def get_product(product_id: str):
    return inventory.get(product_id)