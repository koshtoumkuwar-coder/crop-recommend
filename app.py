import streamlit as st
import numpy as np
import pickle
import pandas as pd
from PIL import Image

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌾",
    layout="wide",
)

# ── Load model ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()

# ── Crop emoji / info map ─────────────────────────────────────────────────────
CROP_INFO = {
    "Rice":        ("🌾", "Staple cereal crop; loves waterlogged, humid conditions."),
    "Maize":       ("🌽", "Versatile cereal used for food, feed & fuel."),
    "Chickpea":    ("🫘", "High-protein legume; drought-tolerant."),
    "KidneyBeans": ("🫘", "Protein-rich legume; needs well-drained soil."),
    "PigeonPeas":  ("🌿", "Drought-hardy legume; popular in tropical regions."),
    "MothBeans":   ("🌱", "Heat & drought tolerant; good for arid zones."),
    "MungBean":    ("🌿", "Fast-growing legume; excellent for short seasons."),
    "Blackgram":   ("🫘", "Nutritious pulse; grows well in black cotton soil."),
    "Lentil":      ("🫘", "Cool-season legume; rich in protein & iron."),
    "Pomegranate": ("🍎", "Hardy fruit; thrives in semi-arid climates."),
    "Banana":      ("🍌", "Tropical fruit; requires warm, humid weather."),
    "Mango":       ("🥭", "King of fruits; loves tropical dry seasons."),
    "Grapes":      ("🍇", "Vine fruit; prefers Mediterranean climate."),
    "Watermelon":  ("🍉", "Summer fruit; needs hot weather & sandy soil."),
    "Muskmelon":   ("🍈", "Sweet melon; loves dry, warm conditions."),
    "Apple":       ("🍎", "Temperate fruit; needs cold winters for dormancy."),
    "Orange":      ("🍊", "Citrus fruit; thrives in subtropical climate."),
    "Papaya":      ("🍈", "Tropical fruit; grows fast in warm conditions."),
    "CoconutTree": ("🥥", "Coastal palm; loves sandy soil & high humidity."),
    "Cotton":      ("🌸", "Cash crop; needs long frost-free season."),
    "Jute":        ("🌿", "Fibre crop; thrives in humid, tropical areas."),
    "Coffee":      ("☕", "Plantation crop; loves shaded, high-altitude zones."),
}

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.8rem;
        font-weight: 800;
        color: #2d6a2d;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        text-align: center;
        color: #555;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .result-box {
        background: linear-gradient(135deg, #e8f5e9, #c8e6c9);
        border-left: 6px solid #388e3c;
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-top: 1.5rem;
    }
    .result-crop {
        font-size: 2rem;
        font-weight: 700;
        color: #1b5e20;
    }
    .result-desc {
        color: #33691e;
        font-size: 1rem;
        margin-top: 0.4rem;
    }
    .section-header {
        font-size: 1.2rem;
        font-weight: 600;
        color: #2d6a2d;
        border-bottom: 2px solid #a5d6a7;
        padding-bottom: 0.3rem;
        margin-top: 1rem;
    }
    .stSlider > div > div { color: #2d6a2d; }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Enter your soil & climate conditions to get the best crop suggestion</div>', unsafe_allow_html=True)

# ── Sidebar: About ────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/color/96/wheat.png", width=80)
    st.title("About")
    st.info(
        "This app uses a **Random Forest** model trained on the "
        "`Crop_recommendation` dataset to predict the most suitable crop "
        "based on soil nutrients, temperature, humidity, pH, and rainfall."
    )
    st.markdown("**Features used:**")
    st.markdown("- N, P, K (soil nutrients)\n- Temperature (°C)\n- Humidity (%)\n- Soil pH\n- Rainfall (mm)")
    st.markdown("---")
    st.markdown("**22 crops** supported 🌱")

# ── Input layout ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">🧪 Soil Nutrients</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    N = st.slider("Nitrogen (N) ratio", 0, 140, 50,
                  help="Ratio of Nitrogen content in soil")
with col2:
    P = st.slider("Phosphorus (P) ratio", 5, 145, 50,
                  help="Ratio of Phosphorus content in soil")
with col3:
    K = st.slider("Potassium (K) ratio", 5, 205, 50,
                  help="Ratio of Potassium content in soil")

st.markdown('<div class="section-header">🌡️ Climate & Soil Conditions</div>', unsafe_allow_html=True)
col4, col5 = st.columns(2)

with col4:
    temperature = st.slider("Temperature (°C)", 8.0, 44.0, 25.0, step=0.5)
    humidity    = st.slider("Humidity (%)",     14.0, 100.0, 70.0, step=0.5)

with col5:
    ph       = st.slider("Soil pH", 3.5, 9.5, 6.5, step=0.1)
    rainfall = st.slider("Rainfall (mm)", 20.0, 300.0, 100.0, step=1.0)

# ── Predict ───────────────────────────────────────────────────────────────────
st.markdown("---")
predict_col, _ = st.columns([1, 3])
with predict_col:
    predict_btn = st.button("🌱 Recommend Crop", use_container_width=True, type="primary")

if predict_btn:
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    prediction = model.predict(features)[0]
    proba      = model.predict_proba(features)[0]
    confidence = round(max(proba) * 100, 1)

    emoji, description = CROP_INFO.get(prediction, ("🌿", "A great crop for your conditions."))

    st.markdown(f"""
    <div class="result-box">
        <div class="result-crop">{emoji} {prediction}</div>
        <div class="result-desc">{description}</div>
        <div style="margin-top:0.8rem; color:#555;">
            Model confidence: <strong>{confidence}%</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Top-5 probabilities
    st.markdown("#### Top-5 Crop Probabilities")
    classes     = model.classes_
    top5_idx    = np.argsort(proba)[::-1][:5]
    top5_crops  = [classes[i] for i in top5_idx]
    top5_probs  = [round(proba[i] * 100, 2) for i in top5_idx]

    prob_df = pd.DataFrame({"Crop": top5_crops, "Probability (%)": top5_probs})
    st.bar_chart(prob_df.set_index("Crop"))

# ── EDA Section ───────────────────────────────────────────────────────────────
st.markdown("---")
with st.expander("📊 Explore the Dataset"):
    df = pd.read_csv("Crop_recommendation.csv")
    st.write(f"Dataset shape: **{df.shape[0]} rows × {df.shape[1]} columns**")

    tab1, tab2, tab3 = st.tabs(["Preview", "Statistics", "Distribution"])

    with tab1:
        st.dataframe(df.head(20), use_container_width=True)

    with tab2:
        st.dataframe(df.describe().T.style.background_gradient(cmap="Greens"),
                     use_container_width=True)

    with tab3:
        selected_feature = st.selectbox(
            "Select feature to visualise",
            ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
        )
        chart_data = df.groupby("label")[selected_feature].mean().sort_values()
        st.bar_chart(chart_data)

st.markdown(
    "<br><center style='color:#aaa;font-size:0.85rem;'>Made with ❤️ using Streamlit · Crop Recommendation Group 2</center>",
    unsafe_allow_html=True,
)
