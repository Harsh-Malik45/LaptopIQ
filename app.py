
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LaptopIQ | Price Predictor",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# LOAD MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "laptop_price_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #0B0D12;
    color: #F1F3F9;
}

.block-container {
    max-width: 1180px;
    padding: 2.5rem 2rem 3rem 2rem;
}

/* Hide default Streamlit elements */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Hero */
.hero {
    background: linear-gradient(120deg, #191D2B, #111521);
    border: 1px solid #292F43;
    border-radius: 20px;
    padding: 34px;
    margin-bottom: 30px;
}

.brand {
    color: #A99AFF;
    font-size: 14px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-title {
    color: #FFFFFF;
    font-size: 38px;
    font-weight: 800;
    margin: 12px 0;
}

.hero-description {
    color: #A7AEC0;
    font-size: 16px;
    line-height: 1.7;
}

.hero-tag {
    display: inline-block;
    background: #25233F;
    color: #B8AAFF;
    border: 1px solid #51468C;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    margin-top: 12px;
}

/* Section headings */
.section-heading {
    font-size: 23px;
    font-weight: 750;
    color: #F5F5FA;
    margin: 28px 0 5px 0;
}

.section-description {
    color: #8991A5;
    font-size: 14px;
    margin-bottom: 18px;
}

/* Form containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #131722;
    border: 1px solid #292F40;
    border-radius: 16px;
    padding: 20px;
}

/* Labels */
label {
    color: #DDE1EE !important;
    font-weight: 550 !important;
}

/* Input fields */
div[data-baseweb="select"] > div {
    background-color: #1C2230;
    border-color: #343B50;
    border-radius: 9px;
}

div[data-baseweb="select"] span {
    color: #F1F3F9;
}

/* Focus states */
div[data-baseweb="select"]:focus-within > div {
    border-color: #8C78FF;
    box-shadow: 0 0 0 1px #8C78FF;
}

/* Prediction button */
div[data-testid="stFormSubmitButton"] button {
    width: 100%;
    height: 54px;
    border-radius: 11px;
    border: none;
    color: white;
    background: linear-gradient(90deg, #7059E8, #987BFF);
    font-size: 16px;
    font-weight: 700;
    transition: 0.2s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: linear-gradient(90deg, #806CF0, #A28AFF);
    transform: translateY(-2px);
}

/* Prediction result */
.result-card {
    background: linear-gradient(120deg, #152C2A, #142B38);
    border: 1px solid #287A69;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 28px;
}

.result-label {
    color: #8CE1C3;
    font-size: 14px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.result-price {
    color: #FFFFFF;
    font-size: 40px;
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #A5B9B6;
    font-size: 13px;
}

/* Footer */
.footer {
    border-top: 1px solid #252B39;
    margin-top: 55px;
    padding-top: 22px;
    text-align: center;
    color: #7F8799;
    font-size: 13px;
}

.footer strong {
    color: #B6A8FF;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
    <div class="brand">LAPTOPIQ · SMART VALUATION</div>
    <div class="hero-title">💻 Used Laptop Price Predictor</div>
    <div class="hero-description">
        Discover what your laptop could be worth.
        Enter its hardware specifications and let our
        Machine Learning model estimate its resale value.
    </div>
    <div class="hero-tag">✦ Powered by Machine Learning</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# INPUT FORM
# ==========================================

st.markdown(
    '<div class="section-heading">Configure your laptop</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Provide accurate specifications for a better estimate.'
    '</div>',
    unsafe_allow_html=True
)

with st.form("prediction_form"):

    # Laptop information
    with st.container(border=True):

        st.markdown("### 🏷️ Laptop Information")

        col1, col2 = st.columns(2)

        with col1:
            brand = st.selectbox(
                "Brand",
                ["Lenovo", "Asus", "HP", "MSI", "Acer", "Apple",
                 "Microsoft", "Dell", "Razer", "LG", "Gigabyte",
                 "Dynabook Toshiba", "Samsung", "Medion",
                 "PcCom", "Alurin"]
            )

        with col2:
            model_name = st.selectbox(
                "Laptop Model",
                ["IdeaPad", "ROG", "Flex Advance", "EliteBook",
                 "ThinkPad", "Modern", "Nitro", "MacBook Pro",
                 "Surface Pro", "Creator", "Latitude", "Legion",
                 "Predator", "Pavilion", "Blade", "Prestige"]
            )

    # Performance specifications
    with st.container(border=True):

        st.markdown("### ⚙️ Performance Specifications")

        col1, col2 = st.columns(2)

        with col1:
            cpu = st.selectbox(
                "Processor",
                ["Intel Core i3", "Intel Core i5", "Intel Core i7",
                 "Intel Core i9", "AMD Ryzen 5", "AMD Ryzen 7",
                 "AMD Ryzen 9", "Apple M1", "Apple M2",
                 "Apple M1 Pro"]
            )

            ram = st.selectbox(
                "RAM (GB)", [4, 8, 16, 32, 64]
            )

        with col2:
            storage = st.selectbox(
                "Storage (GB)", [128, 256, 512, 1000, 2000, 4000]
            )

            storage_type = st.selectbox(
                "Storage Type", ["SSD", "eMMC"]
            )

    # Graphics and display
    with st.container(border=True):

        st.markdown("### 🎮 Graphics & Display")

        col1, col2 = st.columns(2)

        with col1:
            gpu = st.selectbox(
                "Graphics Processor",
                ["Unknown", "RTX 3060", "RTX 3070", "RTX 3080",
                 "GTX 1650", "RTX 3050", "RTX 2070", "RTX 2060",
                 "GTX 1660", "RTX 2080"]
            )

            gpu_available = st.selectbox(
                "Dedicated GPU Available",
                [False, True],
                format_func=lambda x: "Yes" if x else "No"
            )

        with col2:
            screen = st.selectbox(
                "Screen Size (inches)",
                [13.3, 14.0, 15.6, 16.0, 17.3]
            )

            touch = st.selectbox(
                "Touchscreen",
                ["No", "Yes"]
            )

    # Submit button
    st.write("")
    submitted = st.form_submit_button(
        "✦  Calculate Estimated Price",
        use_container_width=True
    )

# ==========================================
# PREDICTION RESULT
# ==========================================

if submitted:

    input_data = pd.DataFrame([{
        "Brand": brand,
        "Model": model_name,
        "CPU": cpu,
        "RAM": ram,
        "Storage": float(storage),
        "Storage type": storage_type,
        "GPU": gpu,
        "Screen": screen,
        "Touch": touch,
        "GPU_Available": gpu_available
    }])

    try:
        prediction = model.predict(input_data)[0]

        if prediction < 0:
            st.warning("The model generated a negative price estimate. Try different specifications.")

        else:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">
                    ✨ Estimated Resale Value
                </div>
                <div class="result-price">
                    {prediction:,.2f}
                </div>
                <div class="result-note">
                    Estimated using your laptop's hardware specifications.
                    This is not a guaranteed market selling price.
                </div>
            </div>
            """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Prediction failed: {e}")

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    <strong>LAPTOPIQ</strong> · Used Laptop Price Prediction
    <br><br>
    Built with Python · Pandas · Scikit-learn · Streamlit
    <br>
    Machine Learning Project
</div>
""", unsafe_allow_html=True)
