import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

operator = st.selectbox(
    "Select operator",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

if st.button("Calculate"):
    if operator == "Addition":
        result = num1 + num2

    elif operator == "Subtraction":
        result = num1 - num2

    elif operator == "Multiplication":
        result = num1 * num2

    elif operator == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Please enter a valid number")
            result = None

    if result is not None:
        st.success(f"Result: {result}")