import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#0f172a,
#1e293b,
#334155
);
}

.title{
text-align:center;
font-size:45px;
font-weight:bold;
color:white;
margin-bottom:5px;
}

.subtitle{
text-align:center;
color:#cbd5e1;
margin-bottom:30px;
}

.result-box{
background:#16a34a;
padding:25px;
border-radius:20px;
text-align:center;
color:white;
font-size:28px;
font-weight:bold;
margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

model = joblib.load("house_price_model.pkl")

st.sidebar.title("📌 Project Information")

st.sidebar.success("""
House Price Prediction System

AIML Summer Internship 2026

Technology:
• Python
• Scikit-Learn
• Streamlit
""")

st.markdown(
'<div class="title">🏠 House Price Prediction System</div>',
unsafe_allow_html=True
)

st.markdown(
'<div class="subtitle">Predict House Prices Using Machine Learning</div>',
unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    area = st.number_input(
        "📐 Area (sq ft)",
        min_value=0.0
    )

    bedrooms = st.number_input(
        "🛏 Bedrooms",
        min_value=0
    )

    bathrooms = st.number_input(
        "🚿 Bathrooms",
        min_value=0
    )

    stories = st.number_input(
        "🏢 Stories",
        min_value=0
    )

    parking = st.number_input(
        "🚗 Parking",
        min_value=0
    )
    with col2:mainroad = st.selectbox(
        "🛣 Main Road",
        [0, 1]
    )

    guestroom = st.selectbox(
        "🛋 Guest Room",
        [0, 1]
    )

    basement = st.selectbox(
        "🏠 Basement",
        [0, 1]
    )

    hotwaterheating = st.selectbox(
        "🔥 Hot Water Heating",
        [0, 1]
    )

    airconditioning = st.selectbox(
        "❄ Air Conditioning",
        [0, 1]
    )

    prefarea = st.selectbox(
        "⭐ Preferred Area",
        [0, 1]
    )

    furnishingstatus = st.number_input(
        "🪑 Furnishing Status",
        min_value=0
    )

st.markdown("---")

if st.button(
    "🔮 Predict House Price",
    use_container_width=True
):

    data = pd.DataFrame([[
        area,
        bedrooms,
        bathrooms,
        stories,
        mainroad,
        guestroom,
        basement,
        hotwaterheating,
        airconditioning,
        parking,
        prefarea,
        furnishingstatus
    ]], columns=[
        'area',
        'bedrooms',
        'bathrooms',
        'stories',
        'mainroad',
        'guestroom',
        'basement',
        'hotwaterheating',
        'airconditioning',
        'parking',
        'prefarea',
        'furnishingstatus'
    ])

    with st.spinner("Calculating House Price..."):
        prediction = model.predict(data)

    st.markdown(
        f'''
        <div class="result-box">
        🏡 Estimated House Price <br><br>
        ₹ {prediction[0]:,.0f}
        </div>
        ''',
        unsafe_allow_html=True
    )

    st.balloons()

st.markdown("---")

st.caption(
    "Developed for AIML Summer Internship 2026 | MNNIT Allahabad"
)