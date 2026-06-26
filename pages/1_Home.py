import streamlit as st

# 设置页面配置（如果在主应用入口中已经设置，可根据实际情况保留或调整）
st.set_page_config(
    page_title="Customer Churn Prediction Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 🎨 1. CLEAN ACADEMIC DASHBOARD STYLING
# ==========================================
st.markdown("""
    <style>
    /* 全局页面内边距优化，提升视觉呼吸感 */
    .block-container { padding-top: 1.8rem; padding-bottom: 2rem; }
    
    /* 学术风格模块分割线 */
    .premium-divider { border: 0; height: 1px; background: linear-gradient(to right, #262730, #111115); margin: 1.5rem 0; }
    
    /* 项目状态标签样式 */
    .status-pill {
        display: inline-block; padding: 4px 12px; border-radius: 50px;
        font-size: 12px; font-weight: 600; margin-right: 8px;
    }
    .pill-active { background-color: rgba(40, 167, 69, 0.15); color: #28a745; border: 1px solid rgba(40, 167, 69, 0.3); }
    
    /* 指标展示卡片样式（保留精致暗色调，去除企业级宣传气味） */
    .metric-summary-box {
        background-color: #16171d;
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid #007bff;
        border-top: 1px solid #252730;
        border-right: 1px solid #111115;
        border-bottom: 1px solid #111115;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }
    .metric-box-title { color: #8a8a98; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; }
    .metric-box-val { color: #ffffff; font-size: 32px; font-weight: 800; margin: 6px 0; }
    .metric-box-caption { color: #5a5a66; font-size: 12px; font-weight: 500; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 🏛️ 2. PROJECT TITLE & ACADEMIC HIERARCHY
# ==========================================
st.title("🎯 Customer Churn Prediction Dashboard")
st.caption("Machine Learning Project | Final Coursework Submission Workspace")

# ==========================================
# 🟢 3. PROJECT RUNTIME STATUS (Simplified)
# ==========================================
st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
status_col1, status_col2 = st.columns([1.5, 0.5])
with status_col1:
    st.markdown("""
        <span class="status-pill pill-active">● Model Status: Trained & Ready</span>
        <span class="status-pill pill-active">● Test Split: Verified</span>
        <span class="status-pill pill-active">● Pipeline: Fixed Matrix</span>
    """, unsafe_allow_html=True)

st.markdown('<div class="premium-divider" style="margin-top:0.6rem; margin-bottom:1.5rem;"></div>', unsafe_allow_html=True)

# ==========================================
# 📊 4. EXPERIMENT METRICS OVERVIEW
# ==========================================
# 朴实呈现核心数据集与选定模型的基准指标
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4, gap="medium")

with kpi_col1:
    st.markdown("""
        <div class="metric-summary-box" style="border-left-color: #007bff;">
            <div class="metric-box-title">📊 Total Dataset Size</div>
            <div class="metric-box-val">7,032</div>
            <div class="metric-box-caption">Rows of Customer Data</div>
        </div>
    """, unsafe_allow_html=True)

with kpi_col2:
    st.markdown("""
        <div class="metric-summary-box" style="border-left-color: #28a745;">
            <div class="metric-box-title">🤖 Selected Algorithm</div>
            <div class="metric-box-val">Logistic Reg.</div>
            <div class="metric-box-caption">Primary Trained Classifier</div>
        </div>
    """, unsafe_allow_html=True)

with kpi_col3:
    st.markdown("""
        <div class="metric-summary-box" style="border-left-color: #ffc107;">
            <div class="metric-box-title">🎯 Testing Accuracy</div>
            <div class="metric-box-val">79.32%</div>
            <div class="metric-box-caption">Overall Classification Score</div>
        </div>
    """, unsafe_allow_html=True)

with kpi_col4:
    st.markdown("""
        <div class="metric-summary-box" style="border-left-color: #17a2b8;">
            <div class="metric-box-title">📈 ROC-AUC Score</div>
            <div class="metric-box-val">0.8345</div>
            <div class="metric-box-caption">Model Discrimination Power</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="premium-divider" style="margin: 1.5rem 0;"></div>', unsafe_allow_html=True)

# ==========================================
# 📋 5. PROJECT ARCHITECTURE & DESCRIPTION
# ==========================================
layout_left, layout_right = st.columns([1.2, 0.8], gap="large")

with layout_left:
    st.markdown("### 📋 Project Description")
    st.markdown("""
    This project focuses on predicting customer churn using historical data. By analyzing key customer attributes—such as demographic backgrounds, contract types, billing structures, and subscribed service modules—the machine learning model identifies classification trends to determine whether a customer is likely to discontinue their subscription.
    
    The primary goal is to provide a structured, data-driven methodology that demonstrates how classification models can be applied to real-world customer retention scenarios.
    """)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 🎯 Core Objectives:")
    st.markdown("- **Churn Classification:** Implement binary classification models to predict user attrition flags.")
    st.markdown("- **Feature Association:** Evaluate which behavioral variables (e.g., tenure length, contract types) correlate most significantly with churn outcomes.")
    st.markdown("- **Analytical Insights:** Provide a user-friendly evaluation interface suitable for testing user profiles against the trained model weights.")

with layout_right:
    st.markdown("### 🧭 Dashboard Navigation")
    st.info("""
    Use the sidebar panel on the left to navigate between different stages of the project:
    
    1. **🎯 Home Page:** Current summary of the project scope, model indicators, and data overview.
    2. **🔍 Predict Page:** Interactive test form to evaluate live customer profiles using the selected classifier.
    3. **📊 Analytics Page:** Detailed experimental report showcasing model comparison tables, confusion matrices, and validation curves.
    4. **📜 About Page:** Overview of project documentation, methodology workflow, and library dependencies.
    """)