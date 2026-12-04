import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Tamil Legal Aid Assistant",
    page_icon="⚖️",
    layout="centered"
)

# Main heading
st.title("⚖️ Tamil-First AI Legal Aid Assistant")

# Subtitle
st.subheader("Consumer and Tenant Law – Tamil Nadu")

st.write(
    "Welcome! This assistant aims to help people understand "
    "basic consumer and tenant legal information."
)

# Language selection
language = st.selectbox(
    "Select your preferred language:",
    ["English", "தமிழ் (Tamil)"]
)

# User problem
st.write("### Describe your problem")

problem = st.text_area(
    "Enter your consumer or rental-related problem here:",
    placeholder="Type your problem..."
)

# Submit button
if st.button("Submit"):
    if problem.strip():
        st.info("Your problem has been received. AI assistance will be added in the next development stage.")
    else:
        st.warning("Please enter your problem first.")

# Disclaimer
st.divider()

st.caption(
    "Disclaimer: This application provides legal information "
    "for educational purposes only. It does not provide professional legal advice."
)