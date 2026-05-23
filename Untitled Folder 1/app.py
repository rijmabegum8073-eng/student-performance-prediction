import streamlit as st
import pickle
import numpy as np

# Must be first line
st.set_page_config(page_title="College Portal", layout="wide", initial_sidebar_state="collapsed")

# Load Model
try:
    model, feature_names = pickle.load(open("model.pkl", "rb"))
except:
    st.error("Model file not found!")
    st.stop()

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Lato:wght@400;500;700&display=swap');

    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    body, html {
        margin: 0 !important;
        padding: 0 !important;
    }

    .stApp {
        background-color: #fafbfc;
    }

    /* LOGIN STYLES */
    .login-bg {
        background: linear-gradient(135deg, #0f2c5f 0%, #1a3a6d 50%, #2d5a8c 100%);
        min-height: 100vh;
        padding: 0;
        margin: 0;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .login-box {
        background: white;
        border-radius: 16px;
        padding: 45px;
        width: 100%;
        max-width: 420px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }

    .login-title {
        font-family: 'Outfit', sans-serif;
        font-size: 28px;
        font-weight: 800;
        text-align: center;
        color: #0f2c5f;
        margin-bottom: 8px;
    }

    .login-subtitle {
        font-family: 'Lato', sans-serif;
        font-size: 13px;
        text-align: center;
        color: #7a8a9a;
        margin-bottom: 32px;
    }

    .form-label {
        font-family: 'Outfit', sans-serif;
        font-size: 13px;
        font-weight: 600;
        color: #1a3a6d;
        margin-bottom: 8px;
        display: block;
    }

    .stTextInput > div > div > input {
        border-radius: 8px !important;
        padding: 12px 14px !important;
        border: 1.5px solid #e0e6f0 !important;
        font-size: 13px !important;
        font-family: 'Lato', sans-serif !important;
        background-color: #f8fafc !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: #2d5a8c !important;
        background-color: white !important;
        box-shadow: 0 0 0 3px rgba(45, 90, 140, 0.1) !important;
    }

    .stTextInput > label {
        display: none !important;
    }

    .stCheckbox > label {
        font-family: 'Lato', sans-serif !important;
        font-size: 13px !important;
        color: #2d3a47 !important;
    }

    .btn-login {
        background: linear-gradient(135deg, #2d5a8c, #1a3a6d) !important;
        color: white !important;
        border: none !important;
        padding: 12px !important;
        border-radius: 8px !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        font-family: 'Outfit', sans-serif !important;
        width: 100% !important;
        margin-top: 20px !important;
        cursor: pointer !important;
    }

    /* MAIN PAGE STYLES */
    .sidebar-title {
        font-family: 'Outfit', sans-serif;
        font-size: 20px;
        font-weight: 800;
        color: #0f2c5f;
    }

    .page-title {
        font-family: 'Outfit', sans-serif;
        font-size: 36px;
        font-weight: 800;
        color: #0f2c5f;
        margin-bottom: 25px;
    }

    .section-title {
        font-family: 'Outfit', sans-serif;
        font-size: 20px;
        font-weight: 700;
        color: #0f2c5f;
        margin-top: 30px;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #2d5a8c;
    }

    .content-box {
        background: white;
        padding: 25px;
        border-radius: 12px;
        margin-bottom: 25px;
        border-left: 4px solid #2d5a8c;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
    }

    .content-box p {
        font-family: 'Lato', sans-serif;
        color: #2d3a47;
        line-height: 1.7;
        font-size: 14px;
    }

    .stat-box {
        background: white;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
        border-top: 3px solid #2d5a8c;
    }

    .stat-number {
        font-family: 'Outfit', sans-serif;
        font-size: 32px;
        font-weight: 800;
        color: #2d5a8c;
    }

    .stat-label {
        font-family: 'Lato', sans-serif;
        font-size: 13px;
        color: #7a8a9a;
        margin-top: 8px;
    }

    .stButton > button {
        background: linear-gradient(135deg, #2d5a8c, #1a3a6d) !important;
        color: white !important;
        border: none !important;
        padding: 12px 24px !important;
        border-radius: 8px !important;
        font-size: 13px !important;
        font-weight: 700 !important;
        font-family: 'Outfit', sans-serif !important;
        width: 100% !important;
    }

    .stSlider > label {
        font-family: 'Outfit', sans-serif;
        color: #0f2c5f;
        font-weight: 600;
        font-size: 13px;
    }

    .stNumberInput > label {
        font-family: 'Outfit', sans-serif;
        color: #0f2c5f;
        font-weight: 600;
        font-size: 13px;
    }

    .stSelectbox > label {
        font-family: 'Outfit', sans-serif;
        color: #0f2c5f;
        font-weight: 600;
        font-size: 13px;
    }

    .result-pass {
        background: linear-gradient(135deg, #f0fdf4, #dcfce7) !important;
        border: 2px solid #22c55e !important;
        color: #166534 !important;
        border-radius: 10px !important;
        padding: 24px !important;
        text-align: center !important;
        font-size: 16px !important;
        font-weight: 700 !important;
        font-family: 'Outfit', sans-serif !important;
        margin-top: 25px !important;
    }

    .result-fail {
        background: linear-gradient(135deg, #fef2f2, #fee2e2) !important;
        border: 2px solid #ef4444 !important;
        color: #991b1b !important;
        border-radius: 10px !important;
        padding: 24px !important;
        text-align: center !important;
        font-size: 16px !important;
        font-weight: 700 !important;
        font-family: 'Outfit', sans-serif !important;
        margin-top: 25px !important;
    }

    .contact-hero {
        background: linear-gradient(135deg, rgba(15, 44, 95, 0.8), rgba(45, 90, 140, 0.8)), 
                    url('https://images.unsplash.com/photo-1541961017774-22ff528466f4?w=1200&h=400&fit=crop');
        background-size: cover;
        background-position: center;
        border-radius: 14px;
        padding: 80px 50px;
        text-align: center;
        margin-bottom: 40px;
        color: white;
    }

    .contact-hero h1 {
        font-family: 'Outfit', sans-serif;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .contact-info-box {
        background: white;
        padding: 28px;
        border-radius: 12px;
        margin-bottom: 25px;
        border-left: 4px solid #2d5a8c;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
    }

    .contact-info-box h4 {
        font-family: 'Outfit', sans-serif;
        font-size: 15px;
        font-weight: 700;
        color: #0f2c5f;
        margin-bottom: 14px;
    }

    .contact-info-box p {
        font-family: 'Lato', sans-serif;
        font-size: 13px;
        color: #2d3a47;
        line-height: 1.9;
    }

    .tech-badge {
        background: linear-gradient(135deg, #f0f5ff, #e6eef8);
        border: 1.5px solid #2d5a8c;
        border-radius: 8px;
        padding: 16px;
        text-align: center;
        color: #0f2c5f;
        font-weight: 600;
        font-size: 12px;
        font-family: 'Outfit', sans-serif;
    }

    h1, h2, h3, h4, h5, h6 {
        color: #0f2c5f !important;
        font-family: 'Outfit', sans-serif !important;
    }

</style>
""", unsafe_allow_html=True)

# ================= LOGIN PAGE =================
if not st.session_state.logged_in:
    
    # Clear everything and show login
    col1, col2, col3 = st.columns([1, 1.5, 1])
    
    with col2:
        st.markdown('<h1 class="login-title">Login</h1>', unsafe_allow_html=True)
        st.markdown('<p class="login-subtitle">Student Portal</p>', unsafe_allow_html=True)
        
        st.markdown('<label class="form-label">Username</label>', unsafe_allow_html=True)
        username = st.text_input("", placeholder="Enter username", label_visibility="collapsed", key="u1")
        
        st.markdown('<label class="form-label" style="margin-top: 15px;">Password</label>', unsafe_allow_html=True)
        password = st.text_input("", type="password", placeholder="Enter password", label_visibility="collapsed", key="p1")
        
        st.checkbox("Remember me", key="rem")
        
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("SIGN IN", use_container_width=True, key="login_btn"):
                if username == "admin" and password == "1234":
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid credentials!")
    
    st.stop()

# ================= MAIN WEBSITE =================

# Sidebar Navigation
with st.sidebar:
    st.title("Portal Menu")
    st.markdown("---")
    menu = st.radio("Select", ["Dashboard", "Prediction", "Contact"], label_visibility="collapsed")
    st.markdown("---")
    if st.button("LOGOUT", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

# ================= DASHBOARD =================
if menu == "Dashboard":
    st.title("Academic Performance System")
    
    st.markdown("""
    Welcome to the Student Performance Prediction Platform. This system leverages advanced machine learning to predict academic outcomes.
    """)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">94%</div>
            <div class="stat-label">Accuracy Rate</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">1.2K+</div>
            <div class="stat-label">Students</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">13</div>
            <div class="stat-label">Parameters</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="stat-box">
            <div class="stat-number">Real-Time</div>
            <div class="stat-label">Analysis</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='section-title'>System Features</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="content-box">
        <p><b>Comprehensive Analysis</b><br>
        The system analyzes academic performance, study habits, behavioral patterns to generate accurate predictions.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="content-box">
        <p><b>Predictive Insights</b><br>
        Receive detailed predictions and personalized recommendations to support student success.</p>
        </div>
        """, unsafe_allow_html=True)

# ================= PREDICTION =================
elif menu == "Prediction":
    st.title("Performance Prediction")
    
    st.markdown("<h2 class='section-title'>Academic Information</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        G3 = st.number_input("Final Grade (0-20)", 0, 20, 15)
    with col2:
        studytime = st.slider("Study Time (1-4)", 1, 4, 2)
    with col3:
        absences = st.number_input("Absences", 0, 100, 5)
    
    st.markdown("<h2 class='section-title'>Personal Details</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        sex_input = st.selectbox("Gender", ["Female", "Male"])
        sex_M = 1 if sex_input == "Male" else 0
    with col2:
        romantic_input = st.selectbox("Relationship", ["Single", "In Relationship"])
        romantic_yes = 1 if romantic_input == "In Relationship" else 0
    with col3:
        Parents_edu = st.slider("Parental Education (0-4)", 0, 4, 2)
    
    st.markdown("<h2 class='section-title'>Behavioral Metrics</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        freetime = st.slider("Free Time (1-5)", 1, 5, 3)
    with col2:
        goout = st.slider("Social Activity (1-5)", 1, 5, 3)
    with col3:
        Walc = st.slider("Weekend Activity (1-5)", 1, 5, 2)
    
    st.markdown("<h2 class='section-title'>School Information</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        reason = st.selectbox("School Selection", ["Home", "Other", "Reputation"])
        reason_home = 1 if reason == "Home" else 0
        reason_other = 1 if reason == "Other" else 0
        reason_reputation = 1 if reason == "Reputation" else 0
    with col2:
        StereotypeActivation = st.slider("Social Factor (0-5)", 0, 5, 2)
    
    if st.button("GENERATE PREDICTION", use_container_width=True):
        input_data = np.array([[
            studytime, freetime, Walc, goout,
            Parents_edu, absences, G3,
            sex_M, romantic_yes,
            reason_home, reason_other,
            reason_reputation,
            StereotypeActivation
        ]])
        
        prediction = model.predict(input_data)
        
        if prediction[0] == 1:
            st.markdown('<div class="result-pass">RESULT: PASS</div>', unsafe_allow_html=True)
            st.success("Student is projected to pass")
        else:
            st.markdown('<div class="result-fail">RESULT: FAIL</div>', unsafe_allow_html=True)
            st.error("Student is at risk of failing")

# ================= CONTACT =================
elif menu == "Contact":
    
    st.markdown("""
    <div class="contact-hero">
        <h1>Institution Information</h1>
        <p>Kristujayanti University - Academic Excellence Portal</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='section-title'>Campus Location</h2>", unsafe_allow_html=True)
    
    st.markdown("""
    <iframe class="university-map" style="width:100%; height:400px; border-radius:10px; border:2px solid #2d5a8c;" src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3887.4428892571167!2d77.59375!3d12.97465!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bae13b23a9b5f5d%3A0x1234567890ab!2sChrist%20University!5e0!3m2!1sen!2sin!4v1234567890" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='section-title'>Contact Information</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="contact-info-box">
            <h4>Development Team</h4>
            <p>
                Developer: S Rijma Begum<br>
                Email: rijmabegum@email.com<br>
                LinkedIn: linkedin.com
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="contact-info-box">
            <h4>University</h4>
            <p>
                Institution: Kristujayanti University<br>
                Email: kju@kristujayanti.edu<br>
                Phone: +91-8618653439
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<h2 class='section-title'>Technologies</h2>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="tech-badge">Python</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="tech-badge">Scikit-learn</div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="tech-badge">Random Forest</div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="tech-badge">Streamlit</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info-box">
        <h4>System Details</h4>
        <p>
            Model Accuracy: 94%<br>
            Training Data: 1,200+ Students<br>
            Parameters: 13 Features<br>
            Output: Pass/Fail Prediction
        </p>
    </div>
    """, unsafe_allow_html=True)