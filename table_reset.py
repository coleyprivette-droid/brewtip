from db import get_connection

def reset_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Drop existing tables (if any)
    cursor.execute("DROP TABLE IF EXISTS inventory_events")
    cursor.execute("DROP TABLE IF EXISTS daily_inventory_counts")
    cursor.execute("DROP TABLE IF EXISTS ingredients")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("DROP TABLE IF EXISTS companies")

    # Create companies table
    cursor.execute("""
    CREATE TABLE companies (
        company_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL
    )
    """)

    # Create users table
    cursor.execute("""
    CREATE TABLE users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        role ENUM('worker','manager','admin') NOT NULL,
        company_id INT NOT NULL,
        FOREIGN KEY (company_id) REFERENCES companies(company_id)
    )
    """)

    # Create ingredients table
    cursor.execute("""
    CREATE TABLE ingredients (
        ingredient_id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        company_id INT NOT NULL,
        FOREIGN KEY (company_id) REFERENCES companies(company_id)
    )
    """)

    # Create daily_inventory_counts table
    cursor.execute("""
    CREATE TABLE daily_inventory_counts (
        count_id INT AUTO_INCREMENT PRIMARY KEY,
        ingredient_id INT NOT NULL,
        counted_quantity DECIMAL(10,2) NOT NULL,
        counted_by INT NOT NULL,
        count_date DATE NOT NULL,
        FOREIGN KEY (ingredient_id) REFERENCES ingredients(ingredient_id),
        FOREIGN KEY (counted_by) REFERENCES users(user_id)
    )
    """)

    # Create inventory_events table
    cursor.execute("""
    CREATE TABLE inventory_events (
        event_id INT AUTO_INCREMENT PRIMARY KEY,
        ingredient_id INT NOT NULL,
        event_type VARCHAR(255),
        quantity_change DECIMAL(10,2),
        reference VARCHAR(255),
        event_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (ingredient_id) REFERENCES ingredients(ingredient_id)
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("Tables reset successfully.")

if __name__ == "__main__":
    reset_tables()
