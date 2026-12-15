vegetables = [
    {"name": "Parsnip", "type": "root", "quantity": 4},
    {"name": "Broccoli", "type": "brassica", "quantity": 1},
    {"name": "Carrot", "type": "root", "quantity": 5},
    {"name": "Onion", "type": "bulb", "quantity": 3},
    {"name": "Chard", "type": "leaf", "quantity": 3},
    {"name": "Runner beans", "type": "legume", "quantity": 8},
]


def count_veg(vegetables, veg_type):
    total = 0
    for veg in vegetables:
        if veg["type"] == veg_type:
            total += veg["quantity"]
    return total


print(count_veg(vegetables, "root"))