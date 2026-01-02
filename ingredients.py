from db import get_connection

def get_ingredients_for_company(company_id):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT ingredient_id, name
        FROM ingredients
        WHERE company_id = %s
    """, (company_id,))
    ingredients = cur.fetchall()
    cur.close()
    conn.close()
    return ingredients
