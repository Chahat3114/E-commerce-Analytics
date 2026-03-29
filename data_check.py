import sqlite3

def run_query(cursor, query, title):
    print(f"\n--- {title} ---")
    cursor.execute(query)
    for row in cursor.fetchall():
        print(row)

with sqlite3.connect("ecommerce.db") as conn:
    cursor = conn.cursor()

    run_query(cursor, "SELECT * FROM customers", "Customers")
    run_query(cursor, "SELECT * FROM products", "Products")
    run_query(cursor, "SELECT * FROM orders", "Orders")

    run_query(cursor, """
    SELECT SUM(products.price * orders.quantity)
    FROM orders
    JOIN products ON orders.product_id = products.id
    """, "Total Revenue")

    run_query(cursor, """
    SELECT products.name, SUM(orders.quantity)
    FROM orders
    JOIN products ON orders.product_id = products.id
    GROUP BY products.name
    ORDER BY SUM(orders.quantity) DESC
    LIMIT 1
    """, "Top Product")

    run_query(cursor, """
    SELECT order_date,
           SUM(products.price * orders.quantity) AS daily_sales,
           SUM(SUM(products.price * orders.quantity)) OVER (ORDER BY order_date)
    FROM orders
    JOIN products ON orders.product_id = products.id
    GROUP BY order_date
    """, "Running Total")

    print("\n--- Top Customer ---")
    cursor.execute("""
    SELECT name, total_spent FROM (
        SELECT customers.name,
               SUM(orders.quantity * products.price) AS total_spent,
               RANK() OVER (ORDER BY SUM(orders.quantity * products.price) DESC) AS rnk
        FROM orders
        JOIN customers ON orders.customer_id = customers.id
        JOIN products ON orders.product_id = products.id
        GROUP BY customers.name
    )
    WHERE rnk = 1
    """)
    print(cursor.fetchone())
