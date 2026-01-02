# counts.py
from db import get_connection
from datetime import date

def submit_daily_count(ingredient_id, counted_quantity, user_id, count_date=date.today()):
    """Submit daily inventory. Overwrites previous count for same ingredient/date."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO daily_inventory_counts
        (ingredient_id, counted_quantity, counted_by, count_date)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE counted_quantity = VALUES(counted_quantity)
    """, (ingredient_id, counted_quantity, user_id, count_date))
    conn.commit()
    cursor.close()
    conn.close()

def get_inventory(company_id=None, start_date=None, end_date=None):
    """Fetch inventory counts for a company and optional date range."""
    conn = get_connection()
    import pandas as pd
    query = "SELECT dic.count_id, i.name AS ingredient, dic.counted_quantity, dic.count_date, u.name AS counted_by, i.company_id FROM daily_inventory_counts dic JOIN ingredients i ON dic.ingredient_id = i.ingredient_id JOIN users u ON dic.counted_by = u.user_id"
    params = []
    conditions = []
    if company_id:
        conditions.append("i.company_id = %s")
        params.append(company_id)
    if start_date:
        conditions.append("dic.count_date >= %s")
        params.append(start_date)
    if end_date:
        conditions.append("dic.count_date <= %s")
        params.append(end_date)
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    df = pd.read_sql(query, conn, params=params)
    conn.close()
    return df
