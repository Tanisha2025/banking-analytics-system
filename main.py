import mysql.connector
from datetime import datetime

# ---------- DB CONNECTION ----------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="banking_system"
)
cursor = conn.cursor()
print("✅ Database connected successfully")


# ---------- CUSTOMER CRUD ----------

def add_customer():
    cid = int(input("Customer ID: "))
    name = input("Name: ")
    email = input("Email: ")
    phone = input("Phone: ")

    cursor.execute(
        "INSERT INTO Customers(CustomerID, Name, Email, Phone_no) VALUES (%s,%s,%s,%s)",
        (cid, name, email, phone)
    )
    conn.commit()
    print("✅ Customer added")


def view_customers():
    cursor.execute("SELECT * FROM Customers")
    for row in cursor.fetchall():
        print(row)


def update_customer():
    cid = int(input("Enter Customer ID to update: "))
    phone = input("New Phone: ")

    cursor.execute(
        "UPDATE Customers SET Phone_no=%s WHERE CustomerID=%s",
        (phone, cid)
    )
    conn.commit()
    print("✅ Customer updated")


def delete_customer():
    cid = int(input("Enter Customer ID to delete: "))
    cursor.execute("DELETE FROM Customers WHERE CustomerID=%s", (cid,))
    conn.commit()
    print("✅ Customer deleted")


# ---------- ACCOUNT CRUD ----------

def create_account():
    cid = int(input("Customer ID: "))
    branch_id = int(input("Branch ID: "))
    acc_type = input("Account Type (Savings/Current): ")
    balance = float(input("Opening Balance: "))

    cursor.execute("""
        INSERT INTO Accounts(CustomerID, BranchID, AccountType, Balance)
        VALUES (%s,%s,%s,%s)
    """, (cid, branch_id, acc_type, balance))
    conn.commit()
    print("✅ Account created")


def view_accounts():
    cursor.execute("""
        SELECT a.AccountID, c.Name, b.BranchName, a.AccountType, a.Balance
        FROM Accounts a
        JOIN Customers c ON a.CustomerID=c.CustomerID
        JOIN Branches b ON a.BranchID=b.BranchID
    """)
    for row in cursor.fetchall():
        print(row)


def close_account():
    acc_id = int(input("Account ID to close: "))
    cursor.execute(
        "UPDATE Accounts SET Status='Closed' WHERE AccountID=%s",
        (acc_id,)
    )
    conn.commit()
    print("✅ Account closed")


# ---------- TRANSACTIONS (AUTO UPDATE BALANCE) ----------

def deposit():
    acc_id = int(input("Account ID: "))
    amt = float(input("Amount: "))

    cursor.callproc('deposit_money', [acc_id, amt])
    conn.commit()
    print("✅ Deposit successful")


def withdraw():
    acc_id = int(input("Account ID: "))
    amt = float(input("Amount: "))

    try:
        cursor.callproc('withdraw_money', [acc_id, amt])
        conn.commit()
        print("✅ Withdrawal successful")
    except mysql.connector.Error as err:
        print(f"❌ Error: {err}")


def view_transactions():
    cursor.execute("""
        SELECT t.TransactionID, c.Name, t.TransactionType, t.Amount, t.TransactionDate
        FROM Transactions t
        JOIN Accounts a ON t.AccountID=a.AccountID
        JOIN Customers c ON a.CustomerID=c.CustomerID
        ORDER BY t.TransactionDate DESC
    """)
    for row in cursor.fetchall():
        print(row)


# ---------- MENU ----------

while True:
    print("""
========= BANKING SYSTEM =========
1. Add Customer (C)
2. View Customers (R)
3. Update Customer (U)
4. Delete Customer (D)

5. Create Account (C)
6. View Accounts (R)
7. Close Account (U)

8. Deposit Money
9. Withdraw Money
10. View Transactions

11. Exit
""")

    ch = int(input("Enter choice: "))

    if ch == 1: add_customer()
    elif ch == 2: view_customers()
    elif ch == 3: update_customer()
    elif ch == 4: delete_customer()
    elif ch == 5: create_account()
    elif ch == 6: view_accounts()
    elif ch == 7: close_account()
    elif ch == 8: deposit()
    elif ch == 9: withdraw()
    elif ch == 10: view_transactions()
    elif ch == 11:
        print("👋 Bye")
        break
    else:
        print("❌ Invalid choice")

conn.close()
