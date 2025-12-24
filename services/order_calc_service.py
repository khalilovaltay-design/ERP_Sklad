# services/order_calc_service.py

from services.stock_read_service import get_available_qty
from services.pricing_service import get_customer_price


def calculate_order_row(customer_id: int, row: dict):
    """
    row = {
      brand,
      batch,
      expiry_date,
      unit_qty,        # ед. в упаковке
      packages         # упаковок
    }
    """

    # ручной ввод
    unit_qty = int(row["unit_qty"])
    packages = int(row["packages"])

    requested_qty = unit_qty * packages

    # остаток из базы
    available_qty = get_available_qty(row["brand"], row["batch"])

    # частичная отгрузка
    actual_qty = min(requested_qty, available_qty)

    # цена для покупателя
    price_with_vat = get_customer_price(
        customer_id,
        row["brand"],
        row["batch"],
        row["expiry_date"]
    )

    price_sum = actual_qty * price_with_vat

    return {
        "requested_qty": requested_qty,
        "available_qty": available_qty,
        "actual_qty": actual_qty,
        "price_with_vat": price_with_vat,
        "price_sum": price_sum,
        "boxes": actual_qty // unit_qty if unit_qty else 0
    }
