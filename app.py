import streamlit as st
import pandas as pd
import hashlib

# Web App Configuration
st.set_page_config(
    page_title="Site Lookup Portal",
    page_icon="🗼",
    layout="wide"
)

# ==============================================================================
# CLEAN PURE WHITE THEME & MODERN UI CSS
# ==============================================================================
custom_css = """
<style>
/* Hide default Streamlit headers, footers & toolbars */
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.stAppToolbar {display: none;}
[data-testid="stHeader"] {display: none;}

/* Main App Container - Pure White Theme */
.stApp {
    background-color: #FFFFFF !important;
    color: #1E293B;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

/* Center Content & Padding */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 900px !important;
}

/* ---------------- LOGIN CARD STYLING ---------------- */
div[data-testid="stVerticalBlock"] > div:has(div.login-card) {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 40px 30px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
    text-align: center;
}

.login-header-icon {
    font-size: 40px;
    margin-bottom: 5px;
}

/* ---------------- SEARCH CARD ---------------- */
div[data-testid="stVerticalBlock"] > div:has(div.search-card) {
    background: #FAFAFA;
    border-radius: 14px;
    padding: 22px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 5px rgba(0,0,0,0.02);
}

.card-title {
    font-weight: 700;
    font-size: 16px;
    color: #1E293B;
    margin-bottom: 12px;
    letter-spacing: 0.3px;
}

/* Input Fields */
.stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1px solid #D1D5DB !important;
    background-color: #FFFFFF !important;
    color: #111827 !important;
    padding: 12px 16px !important;
    font-size: 15px !important;
}

.stTextInput > div > div > input:focus {
    border-color: #1B365D !important;
    box-shadow: 0 0 0 2px rgba(27, 54, 93, 0.1) !important;
}

/* Buttons Styling */
.stButton>button {
    background-color: #1B365D !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    border: none !important;
    height: 44px !important;
}

.stButton>button:hover {
    background-color: #0F2342 !important;
}

/* Alert Notification Banners */
.stAlert {
    border-radius: 10px !important;
    background-color: #E6F4EA !important;
    color: #137333 !important;
    border: 1px solid #CEEAD6 !important;
}

/* Table Styling */
div[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03);
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ==============================================================================
# USERNAME & PASSWORD AUTHENTICATION LOGIC
# ==============================================================================
# Target Credentials
CORRECT_USERNAME = "admin"
# SHA-256 Hash of "Update@123"
CORRECT_PASSWORD_HASH = hashlib.sha256("Update@123".encode()).hexdigest()

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Login Screen UI
if not st.session_state.authenticated:
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown('<div class="login-card"></div>', unsafe_allow_html=True)
        st.markdown('<div class="login-header-icon">🛡️</div>', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; margin-top: 0; color: #1B365D;'>PORTAL LOGIN</h2>", unsafe_allow_html=True)
        st.caption("<p style='text-align: center; color: #64748B;'>Enter your Username and Password</p>", unsafe_allow_html=True)

        username_input = st.text_input("Username", placeholder="Enter Username", key="user_input")
        password_input = st.text_input("Password", type="password", placeholder="Enter Password", key="pass_input")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("LOGIN", use_container_width=True):
            entered_hash = hashlib.sha256(password_input.encode()).hexdigest()
            if username_input.strip() == CORRECT_USERNAME and entered_hash == CORRECT_PASSWORD_HASH:
                st.session_state.authenticated = True
                st.success("Login Successful!")
                st.rerun()
            else:
                st.error("❌ Invalid Username or Password")

    st.stop()

# ==============================================================================
# MAIN APP DASHBOARD
# ==============================================================================

# Header Section (Navy Blue Bar)
header_col1, header_col2 = st.columns([8, 2])
with header_col1:
    st.markdown("""
        <div style="background-color: #1B365D; padding: 22px 28px; border-radius: 14px; margin-bottom: 20px;">
            <div style="display: flex; align-items: center; gap: 15px;">
                <span style="font-size: 32px;">🗼</span>
                <div>
                    <h2 style="color: #FFFFFF; margin: 0; font-size: 22px; font-weight: 700; letter-spacing: 0.5px;">SITE LOOKUP PORTAL</h2>
                    <p style="color: #94A3B8; margin: 2px 0 0 0; font-size: 13px;">Transmission & Network Operations Portal</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

with header_col2:
    st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
    if st.button("➔ LOGOUT"):
        st.session_state.authenticated = False
        st.rerun()

# ==============================================================================
# GOOGLE SHEET CONFIGURATION
# ==============================================================================
SHEET_ID = "1K63F_x1GYxsy1YalxUbogeGnvylOcTQCXY0acMHrQ7A"
SITE_GID = "1503073211"

SITE_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={SITE_GID}"

@st.cache_data(ttl=3)
def load_data(url):
    try:
        df = pd.read_csv(url)
        df.columns = df.columns.astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"Error fetching data from Google Sheet: {e}")
        return pd.DataFrame()

df_site = load_data(SITE_SHEET_URL)

# Single Search Box Section
st.markdown('<div class="search-card"></div>', unsafe_allow_html=True)
st.markdown('<div class="card-title">🔍 SEARCH SITE ID</div>', unsafe_allow_html=True)
site_query = st.text_input("Site ID", placeholder="e.g., SITE-123 or enter Site Code", key="site_search", label_visibility="collapsed").strip()

st.markdown("<br>", unsafe_allow_html=True)

# ----------------- SEARCH RESULTS LOGIC -----------------
if site_query and not df_site.empty:
    site_col = None
    for col in df_site.columns:
        if col.upper().replace(" ", "").replace("_", "") in ["SITECODE", "SITE", "SITEID"]:
            site_col = col
            break
    
    if not site_col:
        site_col = df_site.columns[0]

    filtered_df = df_site[df_site[site_col].astype(str).str.strip().str.upper() == site_query.upper()]

    if not filtered_df.empty:
        st.success(f"✔ Record found for: **{site_query.upper()}**")
        
        site_info = filtered_df.iloc[0]
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric(label="Site Code", value=str(site_info.get(site_col, 'N/A')))
        with m2:
            st.metric(label="Vendor", value=str(site_info.get('Vendor', 'N/A')))
        with m3:
            st.metric(label="City", value=str(site_info.get('cityname', 'N/A')))
        with m4:
            st.metric(label="MBU", value=str(site_info.get('MBU#', 'N/A')))

        st.markdown("<br>", unsafe_allow_html=True)
        
        details_df = filtered_df.T.reset_index()
        details_df.columns = ["Field Name", "Details"]
        st.dataframe(details_df, use_container_width=True, hide_index=True)
    else:
        st.warning(f"❌ No matching record found for Site ID: **{site_query.upper()}**")
