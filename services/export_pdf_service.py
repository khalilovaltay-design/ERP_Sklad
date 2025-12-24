# services/export_pdf_service.py

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from services.shipment_export_service import get_shipments_for_export


def export_shipments_pdf(path, date_from=None, date_to=None, customer_id=None):
    rows = get_shipments_for_export(date_from, date_to, customer_id)

    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4

    y = height - 40
    c.setFont("Helvetica", 9)

    c.drawString(40, y, "История отгрузок")
    y -= 20

    headers = [
        "Дата", "Покупатель", "Бренд", "Серия",
        "Срок", "Кол-во", "Цена", "Сумма"
    ]

    c.drawString(40, y, " | ".join(headers))
    y -= 15

    for r in rows:
        line = f"{r['created_at']} | {r['customer']} | {r['brand']} | {r['batch']} | " \
               f"{r['expiry_date']} | {r['qty']} | {r['price_with_vat']} | {r['price_sum']}"
        c.drawString(40, y, line)
        y -= 12

        if y < 40:
            c.showPage()
            y = height - 40
            c.setFont("Helvetica", 9)

    c.save()
