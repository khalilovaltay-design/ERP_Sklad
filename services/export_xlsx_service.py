# services/export_xlsx_service.py

import pandas as pd
from services.shipment_export_service import get_shipments_for_export


def export_shipments_xlsx(path, date_from=None, date_to=None, customer_id=None):
    rows = get_shipments_for_export(date_from, date_to, customer_id)
    data = [dict(r) for r in rows]

    df = pd.DataFrame(data)
    df.rename(columns={
        "customer": "Покупатель",
        "brand": "Бренд",
        "batch": "Серия",
        "expiry_date": "Срок",
        "qty": "Количество",
        "price_with_vat": "Цена с НДС",
        "price_sum": "Сумма",
        "cost_sum": "Себестоимость",
        "warehouse_address": "Адрес доставки",
        "created_at": "Дата отгрузки"
    }, inplace=True)

    df.to_excel(path, index=False)
