import streamlit as st
import pandas as pd

st.set_page_config(page_title="FarmForce-UE", layout="wide")

st.title("🌱 FarmForce-UE")
st.write("Mobile Decision Support App Prototype (for Upper East Region Farmers)")

# Sidebar navigation
menu = ["Home Dashboard", "Crop Advisory", "Pest Diagnosis", "Market Prices", "Cooperative Hub"]
choice = st.sidebar.radio("Navigate", menu)

# 1. Home Dashboard
if choice == "Home Dashboard":
    st.header("📊 Home Dashboard")
    st.subheader("Weather Update")
    st.info("Today: Sunny, 32°C. No rainfall expected.")
    st.subheader("Daily Farming Tip")
    st.success("Tip: Use mulch to retain soil moisture during dry spells.")

# 2. Crop Advisory
elif choice == "Crop Advisory":
    st.header("🌾 Crop Advisory")
    crops = {
        "Maize": ["Plant early with first rains", "Apply compost at 2 weeks", "Weed regularly"],
        "Millet": ["Use drought-resistant variety", "Thin seedlings after 2 weeks", "Harvest at 90 days"],
        "Tomatoes": ["Stake plants at 3 weeks", "Irrigate twice weekly", "Use solar dryer post-harvest"]
    }
    crop = st.selectbox("Select a crop", list(crops.keys()))
    st.write("**Advisory Steps:**")
    for step in crops[crop]:
        st.write("- ", step)

# 3. Pest Diagnosis
elif choice == "Pest Diagnosis":
    st.header("🐛 Pest & Disease Diagnosis")
    uploaded = st.file_uploader("Upload a crop image")
    if uploaded:
        st.image(uploaded, caption="Uploaded Image", use_column_width=True)
        st.warning("Prototype Output: Possible infestation → Fall Armyworm")

# 4. Market Prices
elif choice == "Market Prices":
    st.header("💹 Market Prices")
    data = {
        "Commodity": ["Maize", "Millet", "Tomatoes", "Groundnuts"],
        "Bolgatanga (GH₵/kg)": [2.5, 3.0, 5.5, 6.0],
        "Navrongo (GH₵/kg)": [2.7, 3.1, 5.3, 5.8],
        "Bawku (GH₵/kg)": [2.6, 3.2, 5.6, 6.2]
    }
    st.dataframe(pd.DataFrame(data))

# 5. Cooperative Hub
elif choice == "Cooperative Hub":
    st.header("🤝 Cooperative Finance Hub")
    st.write("Track group contributions and loans")
    with st.form("coop_form"):
        name = st.text_input("Farmer Name")
        amount = st.number_input("Contribution (GH₵)", min_value=0)
        submit = st.form_submit_button("Add Contribution")
        if submit:
            st.success(f"Recorded {name} contributed GH₵{amount}")
    st.info("Prototype Ledger (future: linked to microfinance APIs)")
