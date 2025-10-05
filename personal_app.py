
import streamlit as st
from datetime import datetime

# ---------------- Backend -----------------
class ExpenseTracker:
    def __init__(self):
        self.expenses = []  # Store as list of dicts

    def add_expense(self, category, amount):
        date = datetime.now().strftime("%Y-%m-%d")
        self.expenses.append({"category": category, "amount": amount, "date": date})
        return f"Added ₹{amount} to {category}"

    def get_summary(self):
        total = sum(exp["amount"] for exp in self.expenses)
        summary = {}
        for exp in self.expenses:
            summary[exp["category"]] = summary.get(exp["category"], 0) + exp["amount"]
        return total, summary


# ---------------- Streamlit Frontend -----------------
if "tracker" not in st.session_state:
    st.session_state.tracker = ExpenseTracker()

st.title("💰 Personal Expense Tracker")

# Input fields
category = st.text_input("Enter Category (food, rent, travel, etc.)")
amount = st.number_input("Enter Amount", min_value=0.0, format="%.2f")

if st.button("Add Expense"):
    if category and amount > 0:
        msg = st.session_state.tracker.add_expense(category, amount)
        st.success(msg)
    else:
        st.error("Please enter a valid category and amount.")

if st.button("Show Summary"):
    total, summary = st.session_state.tracker.get_summary()
    st.write(f"💵 Total Expenses: **₹{total}**")
    st.write("📊 Category Breakdown:")
    st.write(summary)
