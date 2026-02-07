import streamlit as st
from llm_client import call_llm
from prompts import code_security_prompt, specs_security_prompt

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="🛡️ LLM Security Helper",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "AI-powered security analysis for code and GenAI applications"
    }
)

# ============================================================
# CUSTOM CSS STYLING
# ============================================================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Fira+Code:wght@400;500&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0a192f 0%, #112240 50%, #1a365d 100%);
        color: #ffffff;
    }
    
    /* Header Styling */
    h1 {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
        font-size: 3.5rem !important;
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-in-out;
    }
    
    /* Subheader Styling */
    h2, h3 {
        color: #22d3ee !important;
        font-weight: 600;
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #cbd5e1;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        animation: fadeIn 1s ease-in-out;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.05);
        padding: 0.5rem;
        border-radius: 15px;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 0.8rem 1.5rem;
        color: #cbd5e1;
        font-weight: 500;
        border: 1px solid rgba(6, 182, 212, 0.2);
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(6, 182, 212, 0.2);
        transform: translateY(-2px);
        border-color: rgba(6, 182, 212, 0.5);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%) !important;
        color: white !important;
        border-color: transparent !important;
        box-shadow: 0 4px 15px rgba(6, 182, 212, 0.4);
    }
    
    /* Text Areas */
    .stTextArea textarea {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 2px solid rgba(6, 182, 212, 0.3) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-family: 'Fira Code', monospace !important;
        font-size: 0.95rem !important;
        padding: 1rem !important;
        transition: all 0.3s ease !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .stTextArea textarea:focus {
        border-color: rgba(6, 182, 212, 0.8) !important;
        box-shadow: 0 0 20px rgba(6, 182, 212, 0.3) !important;
        background: rgba(255, 255, 255, 0.12) !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #94a3b8 !important;
    }
    
    .stTextArea label {
        color: #cbd5e1 !important;
        font-weight: 500 !important;
        font-size: 1.05rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(6, 182, 212, 0.4);
        width: 100%;
    }
    
    .stButton button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 25px rgba(6, 182, 212, 0.6);
        background: linear-gradient(135deg, #0891b2 0%, #06b6d4 100%);
    }
    
    .stButton button:active {
        transform: translateY(-1px);
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #06b6d4 !important;
    }
    
    /* Warning/Info/Success Messages */
    .stAlert {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        border-left: 4px solid #06b6d4;
        backdrop-filter: blur(10px);
        padding: 1rem;
        animation: slideIn 0.4s ease-out;
    }
    
    /* Markdown Results Container */
    .stMarkdown {
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Result Box Styling */
    .element-container:has(h3) {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 1.5rem;
        border: 1px solid rgba(6, 182, 212, 0.2);
        backdrop-filter: blur(10px);
        margin: 1rem 0;
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 25, 47, 0.95) 0%, rgba(17, 34, 64, 0.95) 100%);
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(6, 182, 212, 0.2);
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: #22d3ee !important;
    }
    
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] li {
        color: #cbd5e1;
    }
    
    /* Info Boxes in Sidebar */
    [data-testid="stSidebar"] .element-container {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border: 1px solid rgba(6, 182, 212, 0.2);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        color: #cbd5e1 !important;
        font-weight: 500;
        border: 1px solid rgba(6, 182, 212, 0.2);
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(6, 182, 212, 0.15);
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateX(-20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* Code blocks in results */
    code {
        background: rgba(0, 0, 0, 0.3) !important;
        padding: 0.2rem 0.4rem !important;
        border-radius: 4px !important;
        color: #22d3ee !important;
        font-family: 'Fira Code', monospace !important;
    }
    
    pre {
        background: rgba(0, 0, 0, 0.3) !important;
        border-radius: 8px !important;
        padding: 1rem !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.2);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #06b6d4 0%, #0891b2 100%);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #0891b2 0%, #06b6d4 100%);
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# HEADER
# ============================================================
st.title("🛡️ LLM Security Helper")
st.markdown('<p class="subtitle">AI-Powered Security Analysis for Code & GenAI Applications</p>', unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("## 📚 About")
    st.markdown("""
    This tool helps you identify and fix security vulnerabilities in:
    - **Code**: Detect SQL injection, XSS, RCE, and more
    - **GenAI Apps**: Map risks to OWASP LLM Top 10 & ATLAS
    """)

# ============================================================
# TABS
# ============================================================
tab1, tab2 = st.tabs(["🔍 Code → Security Fixes", "📄 Specs → Vulnerabilities"])

# ---------------- TAB 1: CODE ANALYSIS ----------------
with tab1:
    st.markdown("### Analyze Code for Security Vulnerabilities")
    st.markdown("Paste your code below and get instant security feedback with suggested fixes.")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        code_input = st.text_area(
            "📝 Paste vulnerable code here:",
            height=300,
            placeholder="// Example: SQL query with string concatenation\nquery = \"SELECT * FROM users WHERE id = '\" + user_id + \"'\";\n\n// Paste your code here...",
            key="code_input"
        )
    
    with col2:
        st.markdown("##### 📊 Stats")
        if code_input:
            lines = len(code_input.split('\n'))
            chars = len(code_input)
            st.metric("Lines", lines)
            st.metric("Characters", chars)
        else:
            st.info("Enter code to see stats")
        
        with st.expander("💡 Example"):
            st.code("""# Vulnerable
query = f"SELECT * FROM users WHERE id={user_id}"

# Secure
cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))""", language="python")
    
    st.markdown("")
    
    if st.button("🔒 Analyze Code Security", key="analyze_code"):
        if not code_input.strip():
            st.warning("⚠️ Please paste some code to analyze.")
        else:
            with st.spinner("🔍 Analyzing security issues..."):
                prompt = code_security_prompt(code_input)
                result = call_llm(prompt)
                
                st.markdown("### 🔐 Security Findings")
                st.markdown(result)
                st.success("✅ Analysis complete!")

# ---------------- TAB 2: SPECS ANALYSIS ----------------
with tab2:
    st.markdown("### Analyze GenAI App Specs for Vulnerabilities")
    st.markdown("Describe your GenAI application to identify potential security risks mapped to OWASP LLM Top 10 and ATLAS.")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        specs_input = st.text_area(
            "📋 Describe your GenAI / Agentic app:",
            height=300,
            placeholder="Example: An autonomous customer support agent that:\n- Has access to user database APIs\n- Can execute refund actions\n- Uses RAG with customer data\n- Accepts natural language queries\n\nDescribe your app here...",
            key="specs_input"
        )
    
    with col2:
        st.markdown("##### 📊 Stats")
        if specs_input:
            words = len(specs_input.split())
            chars = len(specs_input)
            st.metric("Words", words)
            st.metric("Characters", chars)
        else:
            st.info("Enter specs to see stats")
        
        with st.expander("💡 Example"):
            st.markdown("""
            **Sample Spec:**
            
            AI chatbot with:
            - RAG system
            - Email API access
            - User database queries
            - Payment processing
            """)
    
    st.markdown("")
    
    if st.button("🧠 Analyze App Security", key="analyze_specs"):
        if not specs_input.strip():
            st.warning("⚠️ Please provide app specifications to analyze.")
        else:
            with st.spinner("🔍 Mapping vulnerabilities..."):
                prompt = specs_security_prompt(specs_input)
                result = call_llm(prompt)
                
                st.markdown("### 🧠 Potential Vulnerabilities")
                st.markdown(result)
                st.success("✅ Analysis complete!")

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #94a3b8; font-size: 0.9rem;">🛡️ Powered by AI • Built for Security Professionals</p>', 
    unsafe_allow_html=True
)
