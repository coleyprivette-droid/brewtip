from db import get_connection
import pandas as pd
from fpdf import FPDF
from datetime import date

def export_csv(company_id, start_date, end_date):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT d.count_date, i.name AS ingredient, d.counted_quantity
        FROM daily_inventory_counts d
        JOIN ingredients i ON d.ingredient_id = i.ingredient_id
        JOIN users u ON d.counted_by = u.user_id
        WHERE i.company_id = %s AND d.count_date BETWEEN %s AND %s
    """, (company_id, start_date, end_date))
    rows = cur.fetchall()
    conn.close()

    df = pd.DataFrame(rows)
    return df.to_csv(index=False)  # Returns CSV content as string

def export_pdf(company_id, start_date, end_date):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT d.count_date, i.name AS ingredient, d.counted_quantity
        FROM daily_inventory_counts d
        JOIN ingredients i ON d.ingredient_id = i.ingredient_id
        JOIN users u ON d.counted_by = u.user_id
        WHERE i.company_id = %s AND d.count_date BETWEEN %s AND %s
    """, (company_id, start_date, end_date))
    rows = cur.fetchall()
    conn.close()

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Inventory Report ({start_date} → {end_date})", 0, 1, "C")
    pdf.ln(5)

    pdf.set_font("Arial", "", 12)
    for r in rows:
        pdf.cell(0, 8, f"{r['count_date']} - {r['ingredient']}: {r['counted_quantity']}", 0, 1)
    return pdf.output(dest='S').encode('latin-1')  # Returns PDF bytes
