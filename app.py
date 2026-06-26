import streamlit as st

# 1. 整个项目唯一的初始化配置
st.set_page_config(
    page_title="Telco Customer Churn DSS",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 🌟 2. 注册页面路由（把主页托管给 pages/1_Home.py）
pg = st.navigation([
    st.Page("pages/1_Home.py", title="🏠 Home", default=True),
    st.Page("pages/2_Predict.py", title="🔍 Predict Customer"),
    st.Page("pages/3_Analytics.py", title="📊 Analytics"),
    st.Page("pages/4_About.py", title="ℹ️ About")
])

# 3. 驱动页面运行（执行到这里就结束了，后面绝对不能再写任何网页内容！）
pg.run()