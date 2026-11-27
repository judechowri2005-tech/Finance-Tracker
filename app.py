# Student Finance Tracker with Live Currency Rates
# Run with:  streamlit run app.py

import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Student Finance Tracker", page_icon="💰")
st.title(" Student Finance Tracker")
st.write("Track your monthly spending and see it in live currency rates.")

# ---------- 1. Data (kept in session_state so it survives reruns) ----------
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame({
        "Category": ["Food", "Transport", "Books", "Food", "Entertainment"],
        "Description": ["Canteen lunch", "Metro pass", "DBMS book", "Snacks", "Movie"],
        "Amount (INR)": [1500, 800, 600, 400, 500],
    })

# ---------- 2. Sidebar: budget and add-expense form ----------
st.sidebar.header("Settings")
budget = st.sidebar.number_input("Monthly budget (INR)", min_value=0, value=5000, step=500)

st.sidebar.header("Add Expense")
category = st.sidebar.selectbox("Category", ["Food", "Transport", "Books", "Entertainment", "Other"])
description = st.sidebar.text_input("Description")
amount = st.sidebar.number_input("Amount (INR)", min_value=0, step=50)

if st.sidebar.button("Add"):
    new_row = pd.DataFrame({"Category": [category],
                            "Description": [description],
                            "Amount (INR)": [amount]})
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_row], ignore_index=True)

df = st.session_state.expenses

# ---------- 3. Summary numbers ----------
total = df["Amount (INR)"].sum()
remaining = budget - total

col1, col2, col3 = st.columns(3)
col1.metric("Budget", f"₹{budget}")
col2.metric("Spent", f"₹{total}")
col3.metric("Remaining", f"₹{remaining}")

if remaining < 0:
    st.error("You have crossed your budget!")
elif remaining < budget * 0.2:
    st.warning("Less than 20% of your budget is left.")
else:
    st.success("You are within your budget.")

# ---------- 4. Chart and table ----------
st.subheader("Spending by Category")
st.bar_chart(df.groupby("Category")["Amount (INR)"].sum())

st.subheader("All Expenses")
st.dataframe(df)

# ---------- 5. Live currency rates ----------
st.subheader(" Live Currency Rates")
try:
    # Free API, no key needed. Returns 1 INR in other currencies.
    data = requests.get("https://open.er-api.com/v6/latest/INR", timeout=5).json()
    rates = data["rates"]

    for code in ["USD", "EUR", "GBP", "AED"]:
        st.write(f"Total spent in **{code}**: {total * rates[code]:.2f}   (1 INR = {rates[code]:.4f} {code})")
except Exception:
    st.warning("Could not load live rates. Check your internet connection.")
