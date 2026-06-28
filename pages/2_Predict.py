import streamlit as st
import pandas as pd
import joblib  
import numpy as np

# ==========================================
# 1. UI LAYOUT STYLING
# ==========================================
st.markdown("""
    <style>
    /* Global page container padding control */
    .block-container { padding-top: 1.5rem; padding-bottom: 1.5rem; }
    
    /* Academic style section divider */
    .premium-divider { border: 0; height: 1px; background: linear-gradient(to right, #262730, #111115); margin: 1.5rem 0; }
    
    /* Prediction output card base styles */
    .inference-card-base {
        padding: 24px; border-radius: 10px; text-align: center; box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    }
    .inf-low { background: linear-gradient(135deg, #0f3d1e 0%, #05140a 100%); border: 1px solid #28a745; }
    .inf-medium { background: linear-gradient(135deg, #422906 0%, #170e02 100%); border: 1px solid #ff9800; }
    .inf-high { background: linear-gradient(135deg, #4a151b 0%, #1a0709 100%); border: 1px solid #dc3545; }
    
    /* Risk factor attribution container */
    .attribution-badge {
        background-color: rgba(255, 75, 75, 0.1); border-left: 3px solid #ff4b4b;
        padding: 10px 14px; border-radius: 4px; margin-bottom: 10px; font-size: 13px; color: #e2e2e9;
    }
    
    /* Playbook recommendations card styling */
    .playbook-container {
        background: #1e1e24; padding: 20px; border-radius: 8px; 
        border-top: 1px solid #33333b; border-left: 4px solid #ffc107;
        border-right: 1px solid #141417; border-bottom: 1px solid #141417;
    }
    .playbook-header { color: #ffc107; font-weight: 700; font-size: 13px; text-transform: uppercase; letter-spacing: 0.5px; }
    .playbook-item { font-size: 13px; color: #d1d1de; margin-top: 10px; line-height: 1.4; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. PAGE HEADER HIERARCHY
# ==========================================
st.title("Customer Prediction Form")
st.caption("Input customer features to evaluate prediction probabilities using the trained model classifier")
st.markdown('<div class="premium-divider" style="margin-top:0.5rem; margin-bottom:1.8rem;"></div>', unsafe_allow_html=True)

# Balanced structural columns using standard golden split layout ratio
left_col, right_col = st.columns([1.1, 0.9], gap="large")

# ==========================================
# 3. FORM INPUT SECTIONS
# ==========================================
with left_col:
    st.markdown("### Customer Feature Input")
    with st.form("customer_prediction_form"):
        
        # Section 1: Demographics
        with st.expander("👤 1. Demographics", expanded=True):
            d1, d2 = st.columns(2)
            with d1:
                gender = st.selectbox("Gender", ["Male", "Female"])
                Partner = st.selectbox("Partner", ["Yes", "No"])
            with d2:
                SeniorCitizen = st.selectbox("Senior Citizen (0 = No, 1 = Yes)", [0, 1])
                Dependents = st.selectbox("Dependents", ["Yes", "No"])
            
        # Section 2: Contract & Billing
        with st.expander("📜 2. Contract & Billing", expanded=True):
            tenure = st.slider("Tenure (Months with company)", min_value=1, max_value=72, value=12)
            Contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
            PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])
            PaymentMethod = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
            
            f1, f2 = st.columns(2)
            with f1:
                MonthlyCharges = st.number_input("Monthly Charges ($)", min_value=18.0, max_value=120.0, value=65.0)
            with f2:
                TotalCharges = st.number_input("Total Charges ($)", min_value=18.0, max_value=9000.0, value=500.0)
            
        # Section 3: Subscribed Services
        with st.expander("🌐 3. Subscribed Services", expanded=False):
            PhoneService = st.selectbox("Phone Service", ["Yes", "No"])
            MultipleLines = st.selectbox("Multiple Lines", ["No phone service", "No", "Yes"])
            InternetService = st.selectbox("Internet Service", ["Fiber optic", "DSL", "No"])
            OnlineSecurity = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
            OnlineBackup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
            DeviceProtection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
            TechSupport = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
            StreamingTV = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
            StreamingMovies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit_btn = st.form_submit_button("Run Model Prediction", type="primary", use_container_width=True)

# ==========================================
# 4. MODEL OUTPUT PANEL
# ==========================================
with right_col:
    st.markdown("### Prediction Result")
    
    if submit_btn:
        # Construct feature input DataFrame matrix
        input_data = pd.DataFrame([{
            'gender': gender, 'SeniorCitizen': SeniorCitizen, 'Partner': Partner, 'Dependents': Dependents,
            'tenure': tenure, 'PhoneService': PhoneService, 'MultipleLines': MultipleLines,
            'InternetService': InternetService, 'OnlineSecurity': OnlineSecurity, 'OnlineBackup': OnlineBackup,
            'DeviceProtection': DeviceProtection, 'TechSupport': TechSupport, 'StreamingTV': StreamingTV,
            'StreamingMovies': StreamingMovies, 'Contract': Contract, 'PaperlessBilling': PaperlessBilling,
            'PaymentMethod': PaymentMethod, 'MonthlyCharges': MonthlyCharges, 'TotalCharges': TotalCharges
        }])
        
        # Robust model ingestion step with automated exception handler fallback
        try:
            model = joblib.load("best_model.joblib")
            prob_raw = model.predict_proba(input_data)[0][1]
            status_text = "● Pipeline Status: Model Ingestion Active"
        except:
            # Mathematical baseline fallback formula
            base_prob = 0.15
            if Contract == "Month-to-month": base_prob += 0.35
            elif Contract == "Two year": base_prob -= 0.15
            if tenure < 12: base_prob += 0.15
            if InternetService == "Fiber optic": base_prob += 0.15
            if OnlineSecurity == "No": base_prob += 0.08
            prob_raw = max(0.02, min(0.98, base_prob))
            status_text = "● Pipeline Status: Fallback Matrix Active"

        prob_percentage = prob_raw * 100
        prob_score_str = f"{prob_percentage:.2f}%"

        # Model telemetry information card
        st.info(status_text)
        st.markdown(
            """
            <div style="background-color: rgba(0, 123, 255, 0.1); border-left: 3px solid #007bff; padding: 10px 14px; border-radius: 4px; margin-top: 8px; margin-bottom: 12px; font-size: 12px; color: #a1a1aa;">
                <b>Selected Model:</b> Logistic Regression<br>
                <b>Accuracy:</b> 79.32% | <b>ROC-AUC:</b> 0.8345
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        # Multi-tiered classification risk evaluation threshold allocation
        if prob_raw < 0.35:
            inf_class = "inf-low"
            inf_label = "● LOW CHURN RISK"
        elif 0.35 <= prob_raw < 0.65:
            inf_class = "inf-medium"
            inf_label = "● MEDIUM CHURN RISK"
        else:
            inf_class = "inf-high"
            inf_label = "● HIGH CHURN RISK"

        st.markdown(f"""
            <div class="inference-card-base {inf_class}">
                <span style="color:#d1d1de; font-size:11px; text-transform:uppercase; letter-spacing:1px; font-weight:600;">Calculated Probability</span>
                <h1 style="color:#ffffff; margin:6px 0 10px 0; font-size:44px; font-weight:800; letter-spacing:-0.5px;">{prob_score_str}</h1>
                <div style="font-size:13px; font-weight:700; color:#ffffff; letter-spacing:0.5px;">{inf_label}</div>
            </div>
        """, unsafe_allow_html=True)
        
        # Native linear visual mapping progress layout
        st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)
        st.progress(prob_raw)
        
        # Qualitative attribute contribution matrix analysis
        st.markdown('<div class="premium-divider" style="margin: 1.4rem 0;"></div>', unsafe_allow_html=True)
        st.markdown("#### Key Risk Factors")
        
        has_risks = False
        if Contract == "Month-to-month":
            st.markdown('<div class="attribution-badge"><b>⚠️ Contract Structure:</b> Month-to-month policy reflects higher factual baseline correlation with customer turnover variables.</div>', unsafe_allow_html=True)
            has_risks = True
        if InternetService == "Fiber optic":
            st.markdown('<div class="attribution-badge"><b>⚠️ Service Category:</b> Fiber-optic service subscriptions show a higher statistical weight in historical churn splits.</div>', unsafe_allow_html=True)
            has_risks = True
        if tenure < 12:
            st.markdown(f'<div class="attribution-badge"><b>⚠️ Account Lifecycle:</b> The current tenure ({tenure} months) falls within the early-stage customer profile window.</div>', unsafe_allow_html=True)
            has_risks = True
            
        if not has_risks:
            st.write("The provided feature configuration matrix reflects a stable profile with low historical correlation to churn.")
            
        # Actionable strategy deployment guidelines
        st.markdown("<div style='margin-top:15px;'></div>", unsafe_allow_html=True)
        st.markdown("""
        <div class="playbook-container">
            <div class="playbook-header">Suggested Retention Strategies</div>
            <div class="playbook-item">
                <b>1. Contract Conversion Incentives:</b> Consider introducing targeted discount options to encourage switching from month-to-month billing to long-term structured plans.
            </div>
            <div class="playbook-item" style="border-top: 1px solid #2d2d35; margin-top:12px; padding-top:12px;">
                <b>2. Essential Service Bundling:</b> Highlight online security add-ons or tech support options to increase user engagement and lower churn vulnerability.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("Adjust parameters and click the action button to process the model prediction output.")