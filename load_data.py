import sqlite3
import pandas as pd

def create_connection():
    conn = sqlite3.connect("library.db")
    print("✅ Connected to SQLite database!")
    return conn

def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Books (
        isbn TEXT PRIMARY KEY,
        title TEXT,
        category TEXT,
        price REAL,
        status TEXT,
        author TEXT,
        publisher TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer (
        cust_id TEXT PRIMARY KEY,
        name TEXT,
        address TEXT,
        reg_date TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Issue_Status (
        issue_id TEXT PRIMARY KEY,
        cust_id TEXT,
        book_name TEXT,
        issue_date TEXT,
        isbn TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Return_Status (
        return_id TEXT PRIMARY KEY,
        cust_id TEXT,
        book_name TEXT,
        return_date TEXT,
        isbn TEXT
    )
    """)

    conn.commit()
    print("✅ Tables created!")

def load_excel_data(conn, excel_file):
    cursor = conn.cursor()
    excel_data = pd.read_excel(excel_file, sheet_name=None)

    # BOOKS
    for _, row in excel_data['Books'].iterrows():
        cursor.execute("""
        INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            str(row['ISBN']),
            str(row['Book_title']),
            str(row['Category']),
            float(row['Rental_Price']),
            str(row['Status']),
            str(row['Author']),
            str(row['Publisher'])
        ))

    # CUSTOMER
    for _, row in excel_data['Customer'].iterrows():
        cursor.execute("""
        INSERT OR IGNORE INTO Customer VALUES (?, ?, ?, ?)
        """, (
            str(row['Customer_Id']),
            str(row['Customer_name']),
            str(row['Customer_address']),
            str(row['Reg_date'])
        ))

    # ISSUE
    for _, row in excel_data['Issue_Status'].iterrows():
        cursor.execute("""
        INSERT OR IGNORE INTO Issue_Status VALUES (?, ?, ?, ?, ?)
        """, (
            str(row['Issue_Id']),
            str(row['Issued_cust']),
            str(row['Issued_book_name']),
            str(row['Issue_date']),
            str(row['Isbn_book'])
        ))

    # RETURN
    for _, row in excel_data['Return_Status'].iterrows():
        cursor.execute("""
        INSERT OR IGNORE INTO Return_Status VALUES (?, ?, ?, ?, ?)
        """, (
            str(row['Return_id']),
            str(row['Return_cust']),
            str(row['Return_book_name']),
            str(row['Return_date']),
            str(row['isbn_book2'])
        ))

    conn.commit()
    print("✅ Data loaded successfully!")

if __name__ == "__main__":
    conn = create_connection()
    create_tables(conn)
    load_excel_data(conn, "LibraryDataset_xlsx.xlsx")
    conn.close()