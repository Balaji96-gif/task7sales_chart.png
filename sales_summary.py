"""
Task 7: Get Basic Sales Summary from a tiny SQLite DB using Python.
"""

from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Where to keep the SQLite file (same folder as this script)
DB_PATH = Path(__file__).with_name("sales_data.db")

# A few sample rows so you can run the task immediately
SAMPLE_ROWS = [
    ("2024-07-01", "Apple", 10, 1.20),
    ("2024-07-02", "Banana", 5, 0.80),
    ("2024-07-02", "Apple", 7, 1.20),
    ("2024-07-03", "Mango", 3, 2.50),
    ("2024-07-03", "Banana", 12, 0.80),
    ("2024-07-04", "Grapes", 6, 1.75),
    ("2024-07-05", "Apple", 9, 1.20),
]

SUMMARY_SQL = """
SELECT
    product,
    SUM(quantity)                AS total_qty,
    ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""

def ensure_db_with_data():
    """Create the DB and table if needed; seed sample rows if empty."""
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_date TEXT NOT NULL,
                product   TEXT NOT NULL,
                quantity  INTEGER NOT NULL,
                price     REAL NOT NULL
            );
        """)
        cur.execute("SELECT COUNT(*) FROM sales;")
        (count,) = cur.fetchone()
        if count == 0:
            cur.executemany(
                "INSERT INTO sales (sale_date, product, quantity, price) VALUES (?, ?, ?, ?);",
                SAMPLE_ROWS
            )
            conn.commit()

def get_summary_df():
    """Run the SQL summary and return a pandas DataFrame."""
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(SUMMARY_SQL, conn)
    return df

def plot_revenue_bar(df):
    """Plot Revenue by Product and save to PNG."""
    ax = df.plot(kind="bar", x="product", y="revenue", legend=False, title="Revenue by Product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Revenue")
    plt.tight_layout()
    out_path = Path(__file__).with_name("sales_chart.png")
    plt.savefig(out_path)
    plt.close()
    print(f"\nBar chart saved to: {out_path.resolve()}")

def main():
    ensure_db_with_data()
    df = get_summary_df()
    print("\nSales summary (by product):\n")
    print(df.to_string(index=False))
    plot_revenue_bar(df)

if __name__ == "__main__":
    main()




