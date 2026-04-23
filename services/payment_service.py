from services.order_service import calculate_subtotal
from services.order_service import calculate_discount

def calculate_tax_again(order):
    subtotal = calculate_subtotal(order)
    if order["country"] == "BR":
        return subtotal * 0.12
    elif order["country"] == "US":
        return subtotal * 0.07
    return subtotal * 0.10



def payment_label(status):
    if status in ["paid", "approved"]:
        return "OK"
    elif status == "pending":
        return "WAITING"
    return "CHECK"
