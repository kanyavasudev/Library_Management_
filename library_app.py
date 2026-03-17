import streamlit as st
import sqlite3
import pandas as pd
import os

# DATABASE CONNECTION
def get_connection():
    return sqlite3.connect("library.db")

# PAGE CONFIG
st.set_page_config(page_title="Library Management System", layout="wide")
st.title("📚 Library Management System")

# SIDEBAR
menu = st.sidebar.selectbox("Menu", [
    "📖 View Books",
    "➕ Add Book",
    "👥 View Customers",
    "➕ Add Customer",
    "📤 Issue Book",
    "📥 Return Book",
    "📊 Issue Records",
    "📊 Return Records"
])

# IMAGE FUNCTION
def show_image(name):
    path = f"images/{name}"
    if os.path.exists(path):
        st.image(path, width=300)

# 📖 VIEW BOOKS
if menu == "📖 View Books":
    show_image("books.png")
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM Books", conn)
    st.dataframe(df)
    conn.close()

# ➕ ADD BOOK
elif menu == "➕ Add Book":
    show_image("add_book.png")
    st.header("Add Book")

    isbn = st.text_input("ISBN")
    title = st.text_input("Title")
    category = st.text_input("Category")
    price = st.number_input("Price")
    status = st.selectbox("Status", ["Yes", "No"])
    author = st.text_input("Author")
    publisher = st.text_input("Publisher")

    if st.button("Add Book"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO Books VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (isbn, title, category, price, status, author, publisher))
        conn.commit()
        conn.close()
        st.success("✅ Book Added!")

# 👥 VIEW CUSTOMERS
elif menu == "👥 View Customers":
    show_image("customers.png")
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM Customer", conn)
    st.dataframe(df)
    conn.close()

# ➕ ADD CUSTOMER
elif menu == "➕ Add Customer":
    show_image("add_customer.png")
    st.header("Add Customer")

    cust_id = st.text_input("Customer ID")
    name = st.text_input("Name")
    address = st.text_input("Address")
    reg_date = st.date_input("Registration Date")

    if st.button("Add Customer"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO Customer VALUES (?, ?, ?, ?)
        """, (cust_id, name, address, str(reg_date)))
        conn.commit()
        conn.close()
        st.success("✅ Customer Added!")

# 📤 ISSUE BOOK
elif menu == "📤 Issue Book":
    show_image("issue.png")
    st.header("Issue Book")

    issue_id = st.text_input("Issue ID")
    cust_id = st.text_input("Customer ID")
    book_name = st.text_input("Book Name")
    issue_date = st.date_input("Issue Date")
    isbn = st.text_input("ISBN")

    if st.button("Issue Book"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO Issue_Status VALUES (?, ?, ?, ?, ?)
        """, (issue_id, cust_id, book_name, str(issue_date), isbn))
        conn.commit()
        conn.close()
        st.success("✅ Book Issued!")

# 📥 RETURN BOOK
elif menu == "📥 Return Book":
    show_image("return.png")
    st.header("Return Book")

    return_id = st.text_input("Return ID")
    cust_id = st.text_input("Customer ID")
    book_name = st.text_input("Book Name")
    return_date = st.date_input("Return Date")
    isbn = st.text_input("ISBN")

    if st.button("Return Book"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO Return_Status VALUES (?, ?, ?, ?, ?)
        """, (return_id, cust_id, book_name, str(return_date), isbn))
        conn.commit()
        conn.close()
        st.success("✅ Book Returned!")

# 📊 ISSUE RECORDS
elif menu == "📊 Issue Records":
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM Issue_Status", conn)
    st.dataframe(df)
    conn.close()

# 📊 RETURN RECORDS
elif menu == "📊 Return Records":
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM Return_Status", conn)
    st.dataframe(df)
    conn.close()