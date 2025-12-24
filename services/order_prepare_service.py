# services/order_prepare_service.py

from services.order_calc_service import calculate_order_row


def prepare_order(customer_id: int, rows: list):
    """
    rows = список строк заявки (зелёная зона)
    """

    prepared = []
    total_price = 0

    for r in rows:
        calc = calculate_order_row(customer_id, r)
        prepared.append({**r, **calc})
        total_price += calc["price_sum"]

    return {
        "rows": prepared,
        "total_price": total_price
    }
