import streamlit as st

# 设置页面配置
st.set_page_config(
    page_title="Project Overview & Documentation",
    page_icon="📜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 🎨 1. BALANCED ACADEMIC STYLING (呼吸感舒适版)
# ==========================================
st.markdown("""
    <style>
    /* 恢复全局自然的间距，让1、2、3部分完美呼吸 */
    .block-container { padding-top: 1.5rem; padding-bottom: 1.5rem; }
    
    /* 学术风格模块分割线 */
    .premium-divider { 
        border: 0; height: 1px; 
        background: linear-gradient(to right, #262730, #111115); 
        margin: 1.5rem 0 !important;
    }
    
    /* 1. 项目大纲顶栏 Banner */
    .project-summary-banner {
        background: linear-gradient(135deg, #12131a 0%, #0d0e14 100%);
        border-left: 5px solid #007bff; border-top: 1px solid #232530;
        border-right: 1px solid #14151c; border-bottom: 1px solid #14151c;
        padding: 20px; border-radius: 8px; margin-bottom: 5px;
    }
    .summary-text { color: #e2e2e9; font-size: 14px; line-height: 1.6; font-weight: 500; margin: 0; }
    
    /* 2. 研究流向小方盒 */
    .workflow-stage-box {
        background: #16171d; border: 1px solid #2a2c36; border-radius: 8px;
        padding: 14px 10px; text-align: center; height: 100%;
    }
    .stage-badge {
        display: inline-block; background: rgba(82, 146, 255, 0.15); color: #5292ff;
        font-size: 10px; font-weight: 700; padding: 2px 8px; border-radius: 12px;
    }
    .stage-title { color: #ffffff; font-size: 14px; font-weight: 700; margin: 6px 0 4px 0; }
    .stage-desc { color: #8a8a98; font-size: 12px; line-height: 1.3; }
    
    /* 3. 技术工具栈切边卡片 */
    .tech-layer-card {
        background: #14151b; border-top: 3px solid #17a2b8; border-radius: 6px;
        padding: 16px; height: 100%;
        border-left: 1px solid #1f2129; border-right: 1px solid #1f2129; border-bottom: 1px solid #1f2129;
    }
    .layer-title { color: #ffffff; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; }
    .layer-sub { color: #17a2b8; font-size: 12px; font-weight: 600; margin: 2px 0 8px 0; }
    .layer-body { color: #b9b9c3; font-size: 13px; line-height: 1.4; }
    
    /* 4. 研究价值模块卡片 */
    .project-value-card {
        background: linear-gradient(135deg, #1a1712 0%, #100f0b 100%);
        border-left: 5px solid #ffc107; border-top: 1px solid #332d1e;
        border-right: 1px solid #161410; border-bottom: 1px solid #161410;
        padding: 20px; border-radius: 8px;
    }
    
    /* 5. 局部精准锁定：只让第4部分的卡片紧凑往上移，防止大片空白 */
    .academic-provenance-card {
        background: linear-gradient(135deg, #16171d 0%, #111217 100%);
        border: 1px solid #252730; border-top: 3px solid #6c757d; border-radius: 8px;
        padding: 18px 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.4);
        margin-top: -8px !important;  /* 局部精准向上提拉 */
        margin-bottom: 0px !important;
    }
    .prov-meta-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; }
    @media (max-width: 768px) {
        .prov-meta-grid { grid-template-columns: repeat(2, 1fr); }
    }
    .prov-item { background: rgba(255,255,255,0.01); border: 1px solid rgba(255,255,255,0.04); padding: 10px 14px; border-radius: 6px; }
    .prov-label { color: #8a8a98; font-size: 10px; font-weight: 600; text-transform: uppercase; margin-bottom: 3px; }
    .prov-value { color: #ffffff; font-size: 14px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 🏛️ 2. PAGE HEADER & HIERARCHY
# ==========================================
st.title("📜 Project Overview & Documentation")
st.caption("Academic Specifications | System Methodology Workflow & Library Dependencies")
st.markdown('<div class="premium-divider" style="margin-top:0.5rem; margin-bottom:1.5rem;"></div>', unsafe_allow_html=True)

# ==========================================
# 🌟 3. PROJECT OVERVIEW BANNER (项目研究背景)
# ==========================================
st.markdown("""
    <div class="project-summary-banner">
        <p class="summary-text">
            📖 <strong>Project Brief Statement:</strong><br>
            This data analysis project utilizes machine learning classification algorithms to examine and interpret historical customer behavioral data. By translating statistical feature matrices into categorical risk outputs, the system demonstrates how mathematical models can be effectively applied to identify attrition patterns and support data-driven decision workflows.
        </p>
    </div>
""", unsafe_allow_html=True)

# ==========================================
# 🧠 4. SECTION 1: METHODOLOGY & WORKFLOW (研究方法与步骤)
# ==========================================
st.markdown("### 🧠 1. Methodology & Data Workflow")
st.caption("The sequence of categorical and numerical alignment executed during live inference routing.")

w_col1, w_col2, w_col3, w_col4 = st.columns(4, gap="small")

with w_col1:
    st.markdown("""
        <div class="workflow-stage-box">
            <span class="stage-badge">Step 01</span>
            <div class="stage-title">📥 Data Ingestion</div>
            <div class="stage-desc">Captures parameters from the input fields including demographics and billing options.</div>
        </div>
    """, unsafe_allow_html=True)

with w_col2:
    st.markdown("""
        <div class="workflow-stage-box">
            <span class="stage-badge">Step 02</span>
            <div class="stage-title">⚙️ Feature Eng.</div>
            <div class="stage-desc">Encodes user inputs to align structurally with historical pipeline parameters.</div>
        </div>
    """, unsafe_allow_html=True)

with w_col3:
    st.markdown("""
        <div class="workflow-stage-box">
            <span class="stage-badge" style="background:rgba(40,167,69,0.15); color:#28a745;">Step 03</span>
            <div class="stage-title" style="color:#28a745;">🤖 Model Inference</div>
            <div class="stage-desc">Evaluates pre-loaded coefficients to compute the statistical probability metrics.</div>
        </div>
    """, unsafe_allow_html=True)

with w_col4:
    st.markdown("""
        <div class="workflow-stage-box">
            <span class="stage-badge" style="background:rgba(255,193,7,0.15); color:#ffc107;">Step 04</span>
            <div class="stage-title" style="color:#ffc107;">🎯 Result Display</div>
            <div class="stage-desc">Outputs clear categorical classifications alongside recommended strategies.</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

# ==========================================
# 🛠️ 5. SECTION 2: THREE-LAYER TECH STACK (技术栈划分)
# ==========================================
st.markdown("### 🛠️ 2. Tech Stack Registry")
st.caption("Core technical tools and environment dependencies verified for running this project.")

t_col1, t_col2, t_col3 = st.columns(3, gap="medium")

with t_col1:
    st.markdown("""
        <div class="tech-layer-card" style="border-top-color: #ff4b4b;">
            <div class="layer-title">🖥️ 1. Frontend Interface</div>
            <div class="layer-sub">Streamlit Library</div>
            <div class="layer-body">
                <strong>Role:</strong> Manages the presentation layer, handling real-time interactive widgets, form submissions, and evaluation graphs rendering.
            </div>
        </div>
    """, unsafe_allow_html=True)

with t_col2:
    st.markdown("""
        <div class="tech-layer-card" style="border-top-color: #28a745;">
            <div class="layer-title">🧠 2. Machine Learning</div>
            <div class="layer-sub">Scikit-Learn & Joblib</div>
            <div class="layer-body">
                <strong>Role:</strong> Hosts the mathematical classification logic and handles weight model distribution loading to preserve runtime logic consistency.
            </div>
        </div>
    """, unsafe_allow_html=True)

with t_col3:
    st.markdown("""
        <div class="tech-layer-card" style="border-top-color: #007bff;">
            <div class="layer-title">📊 3. Data Processing</div>
            <div class="layer-sub">Pandas & NumPy Engines</div>
            <div class="layer-body">
                <strong>Role:</strong> Constructs internal evaluation dictionary vectors and aligns incoming data frames into structured array blocks.
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

# ==========================================
# 📈 6. SECTION 3: PROJECT VALUE & ANALYSIS (核心研究与应用价值)
# ==========================================
st.markdown("### 📈 3. Project Value & Application Analysis")
st.caption("Evaluating the analytical advantages of applying predictive classifiers to behavioral datasets.")

st.markdown("""
<div class="project-value-card">
    <span style="color: #ffc107; font-weight: bold; font-size:13px; text-transform:uppercase; letter-spacing:0.5px;">💡 Practical Application & Insights:</span>
    <p style="color: #d1d1de; font-size:13px; line-height:1.5; margin-top:8px; margin-bottom:0;">
        • <strong>Proactive Trend Identification:</strong> Unlike retrospective analysis which evaluates user attrition after contract cancellation has already occurred, predictive modeling allows analysts to evaluate data behavior patterns early to spot risks in advance.<br><br>
        • <strong>Multivariate Pattern Matching:</strong> The classification framework handles hidden dependencies across multiple columns simultaneously (e.g., assessing how short tenure scales when combined with specific service choices), bypassing limitations found in simple rule-based filters.<br><br>
        • <strong>Application Case Scenario:</strong> During review sessions, an analyst or support specialist can enter customer account metrics into the prediction form, immediately see the statistical risk category, and apply target retention strategies efficiently.
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 🏛️ 7. SECTION 4: ACADEMIC PROVENANCE (局部精细提拉版)
# ==========================================
# 用带一点点上边距的普通分割线过渡，不再大幅度破坏呼吸感
st.markdown('<div class="premium-divider" style="margin-top: 1.8rem !important; margin-bottom: 0.8rem !important;"></div>', unsafe_allow_html=True)

st.markdown("### 🏛️ 4. Academic Project Provenance")

st.markdown("""
    <div class="academic-provenance-card">
        <div class="prov-meta-grid">
            <div class="prov-item">
                <div class="prov-label">🏫 Institution</div>
                <div class="prov-value" title="UPM">UPM</div>
            </div>
            <div class="prov-item">
                <div class="prov-label">📚 Course Module</div>
                <div class="prov-value" title="CSM3601 AI Project">CSM3601 AI Project</div>
            </div>
            <div class="prov-item">
                <div class="prov-label">⚙️ Project Phase</div>
                <div class="prov-value" title="Final Submission">Final Submission</div>
            </div>
            <div class="prov-item">
                <div class="prov-label">🔒 Project Status</div>
                <div class="prov-value" style="color: #28a745;" title="Verified / Active">Verified / Active</div>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# 页脚优雅留白
st.markdown("<div style='margin-top: 30px;'></div>", unsafe_allow_html=True)
st.caption("<p style='text-align: center; color: #5a5a66; font-size: 11px;'>Universiti Putra Malaysia • CSM3601 AI Project Capstone System Documentation Center</p>", unsafe_allow_html=True)