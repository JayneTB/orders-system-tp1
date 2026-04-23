from services.order_service import calculate_subtotal
from services.order_service import calculate_discount
from config import DEFAULT_TAX_BR, DEFAULT_TAX_US, DEFAULT_TAX_OTHER

def calculate_tax_again(order):
    subtotal = calculate_subtotal(order)
    if order["country"] == "BR":
        return subtotal * DEFAULT_TAX_BR
    elif order["country"] == "US":
        return subtotal * DEFAULT_TAX_US
    return subtotal * DEFAULT_TAX_OTHER




def payment_label(status):
    if status in ["paid", "approved"]:
        return "OK"
    elif status == "pending":
        return "WAITING"
    return "CHECK"
