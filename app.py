import streamlit as st
from src.predict import predict_accident

# ------------------ Page Configuration ------------------ #
st.set_page_config(
    page_title="Smart Accident Risk Predictor",
    page_icon="🚗",
    layout="wide"
)

# ------------------ Custom CSS ------------------ #
# ------------------ Custom CSS ------------------ #
st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#0f172a,#1e293b,#111827);
    color:white;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

/* Header */

.title{
    text-align:center;
    font-size:48px;
    font-weight:700;
    color:white;
    margin-bottom:5px;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:30px;
}

/* Card */

.card{
    background:rgba(255,255,255,0.06);
    backdrop-filter:blur(14px);
    border:1px solid rgba(255,255,255,0.08);
    padding:20px;
    border-radius:18px;
    box-shadow:0 8px 30px rgba(0,0,0,.25);
}

/* Labels */

label{
    color:white !important;
    font-weight:600;
}

/* Inputs */

.stSelectbox>div>div,
.stNumberInput>div>div>input{
    background:#1e293b !important;
    color:white !important;
    border-radius:10px;
}

/* Button */

.stButton>button{
    width:100%;
    height:60px;
    border-radius:14px;
    font-size:20px;
    font-weight:bold;
    border:none;
    color:white;
    background:linear-gradient(90deg,#2563eb,#06b6d4);
    transition:.3s;
}

.stButton>button:hover{
    transform:scale(1.02);
    box-shadow:0 0 20px rgba(37,99,235,.5);
}

/* Result */

.result-box{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(15px);
    border-radius:20px;
    padding:30px;
    text-align:center;
    margin-top:25px;
    border:1px solid rgba(255,255,255,.1);
}

.metric{
    font-size:55px;
    font-weight:800;
    color:#38bdf8;
}

hr{
    border-color:#334155;
}

</style>
""", unsafe_allow_html=True)
# ------------------ Header ------------------ #

st.markdown("""
<div class='title'>
🚗 Smart Accident Risk Predictor
</div>

<div class='subtitle'>
AI-powered prediction system to estimate road accident risk using Machine Learning.
</div>
""", unsafe_allow_html=True)

st.divider()
# ------------------ Layout ------------------ #

left, right = st.columns(2, gap="large")

with left:


    road_type = st.selectbox(
        "Road Type",
        ["urban", "rural", "highway"]
    )

    num_lanes = st.number_input(
        "Number of Lanes",
        min_value=1,
        max_value=10,
        value=2
    )

    curvature = st.number_input(
        "Curvature",
        min_value=0.00,
        max_value=1.00,
        value=0.34,
        step=0.01
    )

    speed_limit = st.number_input(
        "Speed Limit (km/h)",
        min_value=20,
        max_value=150,
        value=45
    )

    lighting = st.selectbox(
        "Lighting",
        ["daylight", "dim", "night"]
    )

    weather = st.selectbox(
        "Weather",
        ["clear", "rainy", "foggy"]
    )

    

with right:

    
    road_signs_present = st.selectbox(
        "Road Signs Present",
        [True, False]
    )

    public_road = st.selectbox(
        "Public Road",
        [True, False]
    )

    time_of_day = st.selectbox(
        "Time of Day",
        ["morning", "afternoon", "evening"]
    )

    holiday = st.selectbox(
        "Holiday",
        [True, False]
    )

    school_season = st.selectbox(
        "School Season",
        [True, False]
    )

    num_reported_accidents = st.number_input(
        "Number of Reported Accidents",
        min_value=0,
        max_value=100,
        value=1
    )


# ------------------ Prediction ------------------ #

if st.button("🚀 Predict Accident Risk"):

    sample = {
        "road_type": road_type,
        "num_lanes": num_lanes,
        "curvature": curvature,
        "speed_limit": speed_limit,
        "lighting": lighting,
        "weather": weather,
        "road_signs_present": road_signs_present,
        "public_road": public_road,
        "time_of_day": time_of_day,
        "holiday": holiday,
        "school_season": school_season,
        "num_reported_accidents": num_reported_accidents
    }

    prediction = predict_accident(sample)

    if prediction < 0.33:
        risk = "🟢 Low Risk"
    elif prediction < 0.66:
        risk = "🟡 Medium Risk"
    else:
        risk = "🔴 High Risk"

    st.markdown(
    f"""
    <div class="result-box">

    <h2 style="color:white;">Prediction Result</h2>

    <div class="metric">
        {prediction:.2f}
    </div>

    <h2 style="color:white;">
        {risk}
    </h2>

    </div>
    """,
    unsafe_allow_html=True
)