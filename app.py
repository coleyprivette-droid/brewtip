from flask import Flask, render_template, request, redirect, url_for, send_file
from users import get_user_info
from ingredients import get_ingredients_for_company
from export import export_csv, export_pdf
from db import get_connection
from io import BytesIO
from datetime import date

# -----------------------------
# Initialize Flask app
# -----------------------------
app = Flask(__name__)

# -----------------------------
# TEMPORARY: manual user ID for testing
# -----------------------------
USER_ID = 1

# -----------------------------
# Home page
# -----------------------------
@app.route("/")
def home():
    return "<h1>Flask is running!</h1>"

# -----------------------------
# Inventory page
# -----------------------------
@app.route("/inventory", methods=["GET", "POST"])
def inventory():
    user = get_user_info(USER_ID)
    ingredients = get_ingredients_for_company(user["company_id"])

    if request.method == "POST":
        conn = get_connection()
        cur = conn.cursor()
        for ingredient in ingredients:
            field_name = f"qty_{ingredient['ingredient_id']}"
            qty = request.form.get(field_name)
            if qty:
                # Insert or overwrite today's count
                cur.execute("""
                    INSERT INTO daily_inventory_counts
                        (ingredient_id, counted_quantity, counted_by, count_date)
                    VALUES (%s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE counted_quantity = VALUES(counted_quantity)
                """, (ingredient['ingredient_id'], qty, user['user_id'], date.today()))
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("inventory"))

    return render_template("inventory.html", ingredients=ingredients)

# -----------------------------
# Export page (CSV + PDF)
# -----------------------------
@app.route("/export", methods=["GET", "POST"])
def export_inventory():
    user = get_user_info(USER_ID)

    if request.method == "POST":
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        file_type = request.form.get("file_type")

        if file_type == "csv":
            csv_data = export_csv(user["company_id"], start_date, end_date)
            return send_file(
                BytesIO(csv_data.encode("utf-8")),
                mimetype="text/csv",
                as_attachment=True,
                download_name=f"inventory_{start_date}_{end_date}.csv"
            )
        else:
            pdf_data = export_pdf(user["company_id"], start_date, end_date)
            return send_file(
                BytesIO(pdf_data),
                mimetype="application/pdf",
                as_attachment=True,
                download_name=f"inventory_{start_date}_{end_date}.pdf"
            )

    return render_template("export.html")

# -----------------------------
# Run Flask app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
