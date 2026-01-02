import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="coffee_app",
        password="1L1keM@th",
        database="coffee_shop",
        autocommit=True
    )

if __name__ == "__main__":
    conn = get_connection()
    print("Database connected successfully")
    conn.close()
