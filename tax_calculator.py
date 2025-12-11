import streamlit as st

def calculate_tax(net_amount, pst_amount, gst_amount):
    # Ensure no division by zero if amounts are missing
    if pst_amount == 0 and gst_amount == 0:
        return None # Indicate invalid input for calculation

    # Calculation logic
    expected_amount_pst = pst_amount / 0.07 if pst_amount > 0 else 0
    expected_amount_gst = gst_amount / 0.05 if gst_amount > 0 else 0

    Difference = expected_amount_pst - expected_amount_gst
    Lower_amount = min(expected_amount_pst, expected_amount_gst)
    code_007 = Lower_amount

    # Determine difference code
    if Difference > 0:
        code_diff = f"Tax Code 001 → ${Difference:.2f}"
    else:
        code_diff = f"Tax Code 008 → ${abs(Difference):.2f}"

    # Determine remaining code
    Reminder = net_amount - max(expected_amount_pst, expected_amount_gst)
    if Reminder > 0:
        code_002 = f"Tax Code 002 → ${Reminder:.2f}"
    else:
        code_002 = f"Credit G/L-002 → ${abs(Reminder):.2f}"

    # Use a well-formed triple-quoted f-string for the output
    msg = f"""
| Detail | Value |
| :--- | :--- |
| **Pre-PST Amount** | ${expected_amount_pst:.2f} |
| **Pre-GST Amount** | ${expected_amount_gst:.2f} |
| **Difference** | **${Difference:.2f}** |
***
### SAP Posting Summary
* **Tax Code 007 (Lower Base):** ${code_007:.2f}
* **Remaining/Credit:** {code_002}
* **Difference Code:** {code_diff}
"""
    return msg

# --- Streamlit User Interface ---

st.set_page_config(layout="centered")
st.title("Telus or Rogers GST/PST Tax Code Calculator")
st.markdown("Enter the amounts below to determine the relevant SAP tax codes for posting.")


# Input fields are placed in a sidebar for a cleaner look
with st.sidebar:
    st.header("Input Amounts")
    net_amount = st.number_input("1. Net Amount (Pre-Tax Amount)", min_value=0.0, format="%.2f", value=0.0)
    pst_amount = st.number_input("2. PST Amount (7%)", min_value=0.0, format="%.2f", value=0.0)
    gst_amount = st.number_input("3. GST Amount (5%)", min_value=0.0, format="%.2f", value=0.0)

# Calculation button
if st.button("Calculate Tax Codes", type="primary"):
    if net_amount <= 0 or (pst_amount == 0 and gst_amount == 0):
        st.error("Please enter a Net Amount and at least one Tax Amount (PST or GST).")
    else:
        result = calculate_tax(net_amount, pst_amount, gst_amount)
        if result:
            st.success("Calculation Successful!")
            st.markdown(result)
            st.markdown(
                """
                ***
                **Disclaimer:** *This is a personal calculation based on specific tax logic and may not be 100% accurate for official accounting purposes.*
                """
            )
        else:
            st.warning("Calculation requires at least one tax amount (PST or GST) to be greater than zero.")