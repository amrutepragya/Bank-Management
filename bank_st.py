import streamlit as st
from pathlib import Path
import json
import random
import string

class Bank:
    database = 'database.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            data = []
    except Exception as err:
        st.error(f"An error occurred: {err}")
        data = []

    @classmethod
    def update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def accountno():
        alpha = random.choices(string.ascii_letters, k=5)
        digits = random.choices(string.digits, k=4)
        id = alpha + digits
        random.shuffle(id)
        return "".join(id)

    @classmethod
    def createaccount(cls, name, email, phone, pin):
        d = {
            "name": name,
            "email": email,
            "phone No.": phone,
            "pin": pin,
            "Account No.": Bank.accountno(),
            "balance": 0
        }
        if len(str(pin)) != 4:
            return "PIN must be 4 digits"
        elif len(str(phone)) != 10:
            return "Phone number must be 10 digits"
        else:
            cls.data.append(d)
            cls.update()
            return f"Account created! Your account number is {d['Account No.']}"

    @classmethod
    def deposit(cls, accNo, pin, amount):
        user_data = [i for i in cls.data if i['Account No.'] == accNo and i["pin"] == pin]
        if not user_data:
            return "User not found"
        if amount <= 0:
            return "Invalid amount"
        elif amount > 10000:
            return "Deposit limit exceeded (max 10000)"
        else:
            user_data[0]['balance'] += amount
            cls.update()
            return "Amount credited successfully"

    @classmethod
    def withdraw(cls, accNo, pin, amount):
        user_data = [i for i in cls.data if i['Account No.'] == accNo and i["pin"] == pin]
        if not user_data:
            return "User not found"
        if amount <= 0:
            return "Invalid amount"
        elif amount > 10000:
            return "Withdrawal limit exceeded (max 10000)"
        elif user_data[0]['balance'] < amount:
            return "Insufficient balance"
        else:
            user_data[0]['balance'] -= amount
            cls.update()
            return "Amount debited successfully"

    @classmethod
    def details(cls, accNo, pin):
        user_data = [i for i in cls.data if i['Account No.'] == accNo and i["pin"] == pin]
        if not user_data:
            return None
        return user_data[0]

# --- Streamlit UI ---
st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox("Menu", ["Create Account", "Deposit", "Withdraw", "Account Details"])

if menu == "Create Account":
    st.subheader("Create Account")
    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    pin = st.text_input("PIN", type="password")
    if st.button("Create"):
        if name and email and phone and pin:
            result = Bank.createaccount(name, email, phone, pin)
            st.success(result)
        else:
            st.error("All fields are required")

elif menu == "Deposit":
    st.subheader("Deposit Money")
    accNo = st.text_input("Account No.")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    if st.button("Deposit"):
        result = Bank.deposit(accNo, pin, amount)
        st.info(result)

elif menu == "Withdraw":
    st.subheader("Withdraw Money")
    accNo = st.text_input("Account No.")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)
    if st.button("Withdraw"):
        result = Bank.withdraw(accNo, pin, amount)
        st.info(result)

elif menu == "Account Details":
    st.subheader("Account Details")
    accNo = st.text_input("Account No.")
    pin = st.text_input("PIN", type="password")
    if st.button("View"):
        details = Bank.details(accNo, pin)
        if details:
            st.json(details)
        else:
            st.error("User not found")