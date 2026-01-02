from db import get_connection

def get_user_info(user_id):
    """Fetch user info including company_id."""
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT user_id, name, role, company_id
        FROM users
        WHERE user_id = %s
    """, (user_id,))
    user = cur.fetchone()
    cur.close()
    conn.close()
    return user

if __name__ == "__main__":
    print(get_user_info(1))
