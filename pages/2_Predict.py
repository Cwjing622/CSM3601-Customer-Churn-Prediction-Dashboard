import streamlit as st
import pandas as pd
import joblib  
import numpy as np

# ==========================================
# 🎨 1. CLEAN ACADEMIC UI STYLING
# ==========================================
st.markdown("""
    <style>
    /* 全局内边距精细控制 */
    .block-container { padding-top: 1.5rem; padding-bottom: 1.5rem; }
    
    /* 学术风格模块分割线 */
    .premium-divider { border: 0; height: 1px; background: linear-gradient(to right, #262730, #111115); margin: 1.5rem 0; }
    
    /* 预测结果展示卡片 */
    .inference-card-base {
        padding: 24px; border-radius: 10px; text-align: center; box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    }
    .inf-low { background: linear-gradient(135deg, #0f3d1e 0%, #05140a 100%); border: 1px solid #28a745; }
    .inf-medium { background: linear-gradient(135deg, #422906 0%, #170e02 100%); border: 1px solid #ff9800; }
    .inf-high { background: linear-gradient(135deg, #4a151b 0%, #1a0709 100%); border: 1px solid #dc3545; }
    
    /* 特征贡献/归因分析小盒子 */
    .attribution-badge {
        background-color: rgba(255, 75, 75, 0.1); border-left: 3px solid #ff4b4b;
        padding: 10px 14px; border-radius: 4px; margin-bottom: 10px; font-size: 13px; color: #e2e2e9;
    }
    
    /* 建议动作面板样式 */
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
# 🏛️ 2. PAGE HEADER HIERARCHY
# ==========================================
st.title("🔍 Customer Prediction Form")
st.caption("Input customer features to evaluate prediction probabilities using the trained model classifier")
st.markdown('<div class="premium-divider" style="margin-top:0.5rem; margin-bottom:1.8rem;"></div>', unsafe_allow_html=True)

# 左右布局保持黄金比例平衡
left_col, right_col = st.columns([1.1, 0.9], gap="large")

# ==========================================
# 📝 3. FORM INPUT SECTIONS (学术化简洁分组)
# ==========================================
with left_col:
    st.markdown("### 📋 Customer Feature Input")
    with st.form("customer_prediction_form"):
        
        # 分组一：人口统计学特征
        with st.expander("👤 1. Demographics", expanded=True):
            d1, d2 = st.columns(2)
            with d1:
                gender = st.selectbox("Gender", ["Male", "Female"])
                Partner = st.selectbox("Partner", ["Yes", "No"])
            with d2:
                SeniorCitizen = st.selectbox("Senior Citizen (0 = No, 1 = Yes)", [0, 1])
                Dependents = st.selectbox("Dependents", ["Yes", "No"])
            
        # 分组二：合同与计费特征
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
            
        # 分组三：订阅服务特征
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
        submit_btn = st.form_submit_button("⚡ Run Model Prediction", type="primary", use_container_width=True)

# ==========================================
# 🎯 4. MODEL OUTPUT PANEL (右侧结果呈现)
# ==========================================
with right_col:
    st.markdown("### 🎯 Prediction Result")
    
    if submit_btn:
        # 特征传递 DataFrame
        input_data = pd.DataFrame([{
            'gender': gender, 'SeniorCitizen': SeniorCitizen, 'Partner': Partner, 'Dependents': Dependents,
            'tenure': tenure, 'PhoneService': PhoneService, 'MultipleLines': MultipleLines,
            'InternetService': InternetService, 'OnlineSecurity': OnlineSecurity, 'OnlineBackup': OnlineBackup,
            'DeviceProtection': DeviceProtection, 'TechSupport': TechSupport, 'StreamingTV': StreamingTV,
            'StreamingMovies': StreamingMovies, 'Contract': Contract, 'PaperlessBilling': PaperlessBilling,
            'PaymentMethod': PaymentMethod, 'MonthlyCharges': MonthlyCharges, 'TotalCharges': TotalCharges
        }])
        
        # 模型文件健壮读取（保证原逻辑不断裂）
        try:
            model = joblib.load("best_model.joblib")
            prob_raw = model.predict_proba(input_data)[0][1]
            status_text = "● Pipeline Status: Model Ingestion Active"
        except:
            # 备用逻辑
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

        st.info(status_text)
        st.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)
        
        # 风险诊断划分（化繁为简，只留最核心学术结果描述）
        if prob_raw < 0.35:
            inf_class = "inf-low"
            inf_label = "🟢 LOW CHURN RISK"
        elif 0.35 <= prob_raw < 0.65:
            inf_class = "inf-medium"
            inf_label = "🟡 MEDIUM CHURN RISK"
        else:
            inf_class = "inf-high"
            inf_label = "🔴 HIGH CHURN RISK"

        st.markdown(f"""
            <div class="inference-card-base {inf_class}">
                <span style="color:#d1d1de; font-size:11px; text-transform:uppercase; letter-spacing:1px; font-weight:600;">Calculated Probability</span>
                <h1 style="color:#ffffff; margin:6px 0 10px 0; font-size:44px; font-weight:800; letter-spacing:-0.5px;">{prob_score_str}</h1>
                <div style="font-size:13px; font-weight:700; color:#ffffff; letter-spacing:0.5px;">{inf_label}</div>
            </div>
        """, unsafe_allow_html=True)
        
        # 原生 Progress Bar 保持概率可视化
        st.markdown("<div style='margin-top:12px;'></div>", unsafe_allow_html=True)
        st.progress(prob_raw)
        
        # 简化版：关键特征关联度分析提示
        st.markdown('<div class="premium-divider" style="margin: 1.4rem 0;"></div>', unsafe_allow_html=True)
        st.markdown("#### 🔍 Feature Association Analysis")
        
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
            st.write("✨ The provided feature configuration matrix reflects a stable profile with low historical correlation to churn.")
            
        # 简化版：对应保留策略建议（改为通俗的客户服务策略建议）
        st.markdown("<div style='margin-top:15px;'></div>", unsafe_allow_html=True)
        st.markdown("""
        <div class="playbook-container">
            <div class="playbook-header">🎯 Suggested Retention Strategies</div>
            <div class="playbook-item">
                <b>1. Contract Conversion Incentives:</b> Consider introducing targeted discount options to encourage switching from month-to-month billing to long-term structured plans.
            </div>
            <div class="playbook-item" style="border-top: 1px solid #2d2d35; margin-top:12px; padding-top:12px;">
                <b>2. Essential Service Bundling:</b> Highlight online security add-ons or tech support options to increase user engagement and lower churn vulnerability.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("👈 Adjust parameters and click the action button to process the model prediction output.")