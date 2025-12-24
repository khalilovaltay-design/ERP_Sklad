# services/export_service.py

import pandas as pd
from services.customers_service import list_customers
from services.sellers_service import list_sellers
from services.history_service import list_history


def export_customers_xlsx(path: str):
    data = [dict(row) for row in list_customers(active_only=False)]
    pd.DataFrame(data).to_excel(path, index=False)


def export_sellers_xlsx(path: str):
    data = [dict(row) for row in list_sellers(active_only=False)]
    pd.DataFrame(data).to_excel(path, index=False)


def export_history_xlsx(path: str):
    data = [dict(row) for row in list_history()]
    pd.DataFrame(data).to_excel(path, index=False)
