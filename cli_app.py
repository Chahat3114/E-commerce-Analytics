import sqlite3
import csv

def show_customers(cursor):
    cursor.execute("SELECT * FROM customers")
    rows = cursor.fetchall()
    print("\nCustomers:")
    for row in rows:
        print(row)

def total_revenue(cursor):
    cursor.execute("""
    SELECT SUM(products.price * orders.quantity)
    FROM orders
    JOIN products ON orders.product_id = products.id
    """)
    result = cursor.fetchone()
    print(f"\n💰 Total Revenue: ₹{result[0]}")

def top_product(cursor):
    cursor.execute("""
    SELECT products.name, SUM(orders.quantity)
    FROM orders
    JOIN products ON orders.product_id = products.id
    GROUP BY products.name
    ORDER BY SUM(orders.quantity) DESC
    LIMIT 1
    """)
    result = cursor.fetchone()
    if result:
        print(f"\n🏆 Top Product: {result[0]} (Sold: {result[1]})")
    else:
        print("\nNo data found!")

def top_customer(cursor):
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
    result = cursor.fetchone()
    if result:
        print(f"\n👑 Top Customer: {result[0]} (₹{result[1]})")
    else:
        print("\nNo data found!")

def export_customers(cursor):
    cursor.execute("SELECT * FROM customers")
    rows = cursor.fetchall()

    with open("customers.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "name", "email"])
        writer.writerows(rows)

    print("\n✅ Customers exported to customers.csv")

# MAIN APP
try:
    with sqlite3.connect("ecommerce.db") as conn:
        cursor = conn.cursor()

        while True:
            print("\n" + "="*35)
            print("   📊 E-COMMERCE ANALYTICS")
            print("="*35)
            print("1. Show Customers")
            print("2. Show Total Revenue")
            print("3. Top Product")
            print("4. Top Customer")
            print("5. Export Customers to CSV")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                show_customers(cursor)

            elif choice == "2":
                total_revenue(cursor)

            elif choice == "3":
                top_product(cursor)

            elif choice == "4":
                top_customer(cursor)

            elif choice == "5":
                export_customers(cursor)

            elif choice == "6":
                print("\n👋 Exiting...")
                break

            else:
                print("\n❌ Invalid choice")

except Exception as e:
    print("\n⚠️ Error occurred:", e)

