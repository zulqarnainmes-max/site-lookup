import streamlit as st
import pandas as pd
import pyotp

# Web App Configuration
st.set_page_config(
    page_title="Site Lookup & Dependencies",
    page_icon="🗼",
    layout="wide"
)

# ==============================================================================
# PURE WHITE THEME & MODERN UI CSS
# ==============================================================================
custom_css = """
<style>
/* Hide default Streamlit headers, footers & toolbars */
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.stAppToolbar {display: none;}
[data-testid="stHeader"] {display: none;}

/* Main App Container - Clean Pure White Theme */
.stApp {
    background-color: #FFFFFF !important;
    color: #1E293B;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

/* Center Content & Padding */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1080px !important;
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

/* ---------------- SEARCH CARDS ---------------- */
div[data-testid="column"] > div:has(div.search-card) {
    background: #FAFAFA;
    border-radius: 14px;
    padding: 18px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 5px rgba(0,0,0,0.02);
}

.card-title {
    font-weight: 700;
    font-size: 15px;
    color: #1E293B;
    margin-bottom: 10px;
    letter-spacing: 0.3px;
}

/* Input Fields */
.stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1px solid #D1D5DB !important;
    background-color: #FFFFFF !important;
    color: #111827 !important;
    padding: 10px 14px !important;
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
    height: 42px !important;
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
# AUTHENTICATION LOGIC
# ==============================================================================
SECRET_KEY = "JBSWY3DPEHPK3PXP"
totp = pyotp.TOTP(SECRET_KEY)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Login Screen UI
if not st.session_state.authenticated:
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.1, 1])
    with col2:
        st.markdown('<div class="login-card"></div>', unsafe_allow_html=True)
        st.markdown('<div class="login-header-icon">🛡️</div>', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; margin-top: 0; color: #1B365D;'>SECURITY LOGIN</h2>", unsafe_allow_html=True)
        st.caption("<p style='text-align: center; color: #64748B;'>Enter 6-Digit Authenticator Code</p>", unsafe_allow_html=True)

        user_code = st.text_input("Passcode", type="password", max_chars=6, placeholder="000000", label_visibility="collapsed")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("VERIFY & LOGIN"):
            if totp.verify(user_code.strip()):
                st.session_state.authenticated = True
                st.success("Access Granted!")
                st.rerun()
            else:
                st.error("❌ Invalid Passcode")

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
                    <h2 style="color: #FFFFFF; margin: 0; font-size: 22px; font-weight: 700; letter-spacing: 0.5px;">SITE LOOKUP & DEPENDENCIES</h2>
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
# GOOGLE SHEET CONFIGURATION (UPDATED WITH YOUR EXACT URL & GID)
# ==============================================================================
SHEET_ID = "1K63F_x1GYxsy1YalxUbogeGnvylOcTQCXY0acMHrQ7A"

SITE_GID = "1503073211"    # Tab 1: Main Site Details
DEP_GID = "1049318638"     # Tab 2: Dependencies & IPs Data (Updated GID)

SITE_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={SITE_GID}"
DEP_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={DEP_GID}"

@st.cache_data(ttl=5) # 5 seconds cache to fetch latest Excel edits instantly
def load_data(url):
    try:
        df = pd.read_csv(url)
        df.columns = df.columns.astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"Error fetching data from Google Sheet: {e}")
        return pd.DataFrame()

df_site = load_data(SITE_SHEET_URL)
df_dep = load_data(DEP_SHEET_URL)

# Dual Search Box Setup
col_search1, col_search2 = st.columns(2)

with col_search1:
    st.markdown('<div class="search-card"></div>', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🔍 SEARCH SITE ID</div>', unsafe_allow_html=True)
    site_query = st.text_input("Site ID", placeholder="e.g., SITE-123", key="site_search", label_visibility="collapsed").strip()

with col_search2:
    st.markdown('<div class="search-card"></div>', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🔗 SEARCH DEPENDENCIES & IPs</div>', unsafe_allow_html=True)
    dep_query = st.text_input("Dependency / IP", placeholder="e.g., SPC 6371", key="dep_search", label_visibility="collapsed").strip()

st.markdown("<br>", unsafe_allow_html=True)

# ----------------- SEARCH RESULTS LOGIC -----------------

# 1. Search Site ID (Tab 1 Data)
if site_query and not df_site.empty:
    site_col = None
    for col in df_site.columns:
        if col.upper().replace(" ", "").replace("_", "") in ["SITECODE", "SITE", "SITEID"]:
            site_col = col
            break

    if site_col:
        filtered_df = df_site[df_site[site_col].astype(str).str.strip().str.upper() == site_query.upper()]

        if not filtered_df.empty:
            st.success(f"✔ Found record for Site ID: **{site_query.upper()}**")
            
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

# 2. Search Dependencies & IPs (Tab 2 Data: GID 1049318638)
elif dep_query and not df_dep.empty:
    mask = df_dep.apply(lambda row: row.astype(str).str.contains(dep_query, case=False, na=False)).any(axis=1)
    filtered_df = df_dep[mask]

    if not filtered_df.empty:
        st.success(f"✔ Found **{len(filtered_df)}** matching record(s) for Dependency (IP): **{dep_query}**")
        
        # Displays the updated dependencies table
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=False
        )
    else:
        st.warning(f"❌ No matching dependency or IP records found for: **{dep_query}**")
