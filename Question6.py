import streamlit as st

st.title("Division Calculator")
st.write("Enter two numbers below to see the result of the division.")

input1 = st.text_input("Enter the first number (dividend):")
input2 = st.text_input("Enter the second number (divisor):")

if st.button("Calculate"):
    try:
        # Convert inputs to floats
        num1 = float(input1)
        num2 = float(input2)
        
      
        result = num1 / num2
        
    except ValueError:
     
        st.error("Invalid input! Please enter numeric values only.")
        
    except ZeroDivisionError:
     
        st.error("Error: You cannot divide by zero.")
        
    else:
      
        st.success(f"Division successful. Result: {result}")