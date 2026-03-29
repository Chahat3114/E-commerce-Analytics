import sqlite3

with sqlite3.connect("ecommerce.db") as conn:
    cursor = conn.cursor()

    customers = [
        ("Chahat", "abcdef12@gmail.com"),
        ("kushal", "ghijk07@gmail.com")
    ]

    products = [
        ("shoes", 3400),
        ("watch", 6000),
        ("shirts", 5000)
    ]

    orders = [
        (1, 1, 1, "2026-06-09"),
        (2, 2, 4, "2026-07-09"),
        (1, 1, 2, "2026-08-09"),
        (2, 2, 1, "2026-09-09")
    ]

    cursor.executemany("INSERT INTO customers(name, email) VALUES (?, ?)", customers)
    cursor.executemany("INSERT INTO products(name, price) VALUES (?, ?)", products)
    cursor.executemany("INSERT INTO orders(customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)", orders)

