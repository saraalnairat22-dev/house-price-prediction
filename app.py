import streamlit as st
import pandas as pd
import joblib
import base64
model = joblib.load("house_price_model.pkl")
feature_names = joblib.load("feature_names.pkl")
st.set_page_config(page_title="House Price Prediction",page_icon="",layout="centered")
with open("house_background.jpg", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode()
st.markdown(f"""
    <style>
    /* ===== Background ===== */
    .stApp {{
        background-image:
            linear-gradient(
                rgba(0, 0, 0, 0.55),
                rgba(0, 0, 0, 0.55)),
            url("data:image/jpeg;base64,{encoded_image}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;}}
    /* ===== Main Content Width ===== */
    .block-container {{
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 3rem;}}
    /* ===== Title ===== */
    .main-title {{
        text-align: center;
        color: white !important;
        font-size: 46px;
        font-weight: 800;
        margin-bottom: 5px;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.7);}}
    /* ===== Subtitle ===== */
    .subtitle {{
        text-align: center;
        color: white !important;
        font-size: 20px;
        margin-bottom: 30px;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.8);}}
    /* ===== Section Title ===== */
    h2, h3 {{
        color: white !important;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.8);}}
    /* ===== Labels ===== */
    label {{
        color: white !important;
        font-weight: 600 !important;
        font-size: 16px !important;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.8);}}
    /* ===== Input Fields ===== */
    div[data-baseweb="input"] {{
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;}}
    div[data-baseweb="select"] {{
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;}}
    /* ===== Number Input ===== */
    input {{
        color: #111111 !important;
        font-weight: 500 !important;}}
    /* ===== Select Box Text ===== */
    div[data-baseweb="select"] div {{
        color: #111111 !important;}}
    /* ===== Button ===== */
    .stButton > button {{
        width: 100%;
        height: 55px;
        border-radius: 12px;
        border: none;
        background-color: #ffffff;
        color: #111111;
        font-size: 19px;
        font-weight: 700;
        margin-top: 20px;
        box-shadow: 0px 5px 15px rgba(0,0,0,0.35);
        transition: 0.3s;}}
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0px 8px 20px rgba(0,0,0,0.45);}}
    /* ===== Result Box ===== */
    .result-box {{
        background-color: rgba(255,255,255,0.96);
        padding: 28px;
        border-radius: 20px;
        text-align: center;
        margin-top: 30px;
        box-shadow: 0px 8px 30px rgba(0,0,0,0.4);}}
    .result-title {{
        color: #222222;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;}}
    .price {{
        color: #111111;
        font-size: 42px;
        font-weight: 800;}}
    .result-text {{
        color: #555555;
        font-size: 15px;}}
    </style>
    """,
    unsafe_allow_html=True)
st.markdown('<div class="main-title">House Price Prediction</div>',unsafe_allow_html=True)
st.markdown('<div class="subtitle">''Predict the estimated price of a house using Machine Learning''</div>',unsafe_allow_html=True)
st.markdown("##  House Information")
area = st.number_input("Area (square feet)",min_value=300,max_value=20000,value=3000)
bedrooms = st.number_input("Number of Bedrooms",min_value=1,max_value=10,value=3)
bathrooms = st.number_input("Number of Bathrooms",min_value=1,max_value=10,value=2)
stories = st.number_input("Number of Stories",min_value=1,max_value=5,value=2)
parking = st.number_input("Number of Parking Spaces",min_value=0,max_value=5,value=1)
col1, col2 = st.columns(2)
with col1:

    mainroad = st.selectbox("Main Road",["No", "Yes"])
    guestroom = st.selectbox("Guest Room",["No", "Yes"])
    basement = st.selectbox("Basement",["No", "Yes"])
    airconditioning = st.selectbox("Air Conditioning",["No", "Yes"])
with col2:
    hotwaterheating = st.selectbox("Hot Water Heating",["No", "Yes"])
    prefarea = st.selectbox("Preferred Area",["No", "Yes"])
    furnishingstatus = st.selectbox("Furnishing Status",["furnished", "semi-furnished","unfurnished" ] )

if st.button(" Predict House Price"):
    input_data = pd.DataFrame({"area": [area],"bedrooms": [bedrooms],"bathrooms": [bathrooms],"stories": [stories],"mainroad_yes": [1 if mainroad == "Yes" else 0],"guestroom_yes":
                               [1 if guestroom == "Yes" else 0],"basement_yes": [ 1 if basement == "Yes" else 0],"hotwaterheating_yes": [ 1 if hotwaterheating == "Yes" else 0],
                               "airconditioning_yes": [ 1 if airconditioning == "Yes" else 0 ],"parking": [parking],"prefarea_yes": [1 if prefarea == "Yes" else 0 ],
                               "furnishingstatus_semi-furnished": [ 1 if furnishingstatus == "semi-furnished" else 0],
                               "furnishingstatus_unfurnished": [1 if furnishingstatus == "unfurnished" else 0 ]})

    input_data = input_data.reindex(columns=feature_names,fill_value=0)
    prediction = model.predict(input_data)[0]
    st.markdown(
        f"""
        <div class="result-box">

            <div class="result-title">
                Estimated House Price
            </div>

            <div class="price">
                {prediction:,.0f}
            </div>

            <div class="result-text">
                Estimated price based on the provided house features.
            </div>

        </div>
        """,
        unsafe_allow_html=True)