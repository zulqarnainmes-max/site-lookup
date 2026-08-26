import streamlit as st
import pandas as pd
import pyotp

# Web App Configuration
st.set_page_config(
    page_title="Site Lookup",
    page_icon="🗼",
    layout="wide"
)

# ==============================================================================
# AESTHETIC RED & WHITE THEME + HIDE TOOLBAR
# ==============================================================================
custom_css = """
<style>
/* Hide default Streamlit headers and footers */
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.stAppToolbar {display: none;}
[data-testid="stHeader"] {display: none;}

/* Background Color Setup (Clean Off-White / Light Gray Aesthetic) */
.stApp {
    background-color: #F8F9FA;
    color: #1A1A1A;
}

/* Red & White Modern Card Layout for Login */
div[data-testid="stVerticalBlock"] > div:has(div.login-card) {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 35px;
    border-top: 6px solid #D32F2F;
    box-shadow: 0 10px 30px rgba(211, 47, 47, 0.08);
    text-align: center;
}

/* Headings Styling */
h1, h2, h3 {
    color: #1A1A1A !important;
    font-weight: 700 !important;
}

/* Primary Red Buttons Styling */
.stButton>button {
    width: 100% !important;
    background-color: #D32F2F !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    height: 45px !important;
    font-weight: 600 !important;
    border: none !important;
    transition: all 0.3s ease !important;
}

.stButton>button:hover {
    background-color: #B71C1C !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 12px rgba(211, 47, 47, 0.25) !important;
}

/* Metric Card Red Accents */
[data-testid="stMetricValue"] {
    color: #D32F2F !important;
    font-weight: 700 !important;
}

/* Input Fields Red Focus Border */
.stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1px solid #E0E0E0 !important;
    background-color: #FFFFFF !important;
    color: #1A1A1A !important;
}

.stTextInput > div > div > input:focus {
    border-color: #D32F2F !important;
    box-shadow: 0 0 0 1px #D32F2F !important;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ==============================================================================
# AUTHENTICATION CONFIGURATION
# ==============================================================================
SECRET_KEY = "JBSWY3DPEHPK3PXP"
totp = pyotp.TOTP(SECRET_KEY)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Centered Login Card
if not st.session_state.authenticated:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown('<div class="login-card"></div>', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; color: #D32F2F;'>🔒</h2>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; margin-top: -15px;'>MEMBER LOGIN</h2>", unsafe_allow_html=True)
        st.caption("<p style='text-align: center; color: #666666;'>Enter 6-Digit Authenticator Passcode</p>", unsafe_allow_html=True)

        user_code = st.text_input("Passcode", type="password", max_chars=6, placeholder="6-Digit Passcode", label_visibility="collapsed")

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

# Header Section
header_col1, header_col2 = st.columns([8, 2])
with header_col1:
    st.title("🗼 SITE LOOKUP & DEPENDENCIES")
    st.caption("Transmission & Network Operations Portal")
with header_col2:
    if st.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.rerun()

st.divider()

# ==============================================================================
# GOOGLE SHEET INTEGRATION (UPDATED WITH YOUR NEW GID)
# ==============================================================================
SHEET_ID = "1K63F_x1GYxsy1YalxUbogeGnvylOcTQCXY0acMHrQ7A"

SITE_GID = "1503073211"    # Tab 1: Site Details
DEP_GID = "1049318638"     # Tab 2: Dependencies & IPs (Updated)

SITE_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={SITE_GID}"
DEP_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={DEP_GID}"

@st.cache_data(ttl=10)
def load_data(url):
    try:
        df = pd.read_csv(url)
        df.columns = df.columns.astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"Error loading sheet data: {e}")
        return pd.DataFrame()

df_site = load_data(SITE_SHEET_URL)
df_dep = load_data(DEP_SHEET_URL)

# 2 Search Columns Layout
col_search1, col_search2 = st.columns(2)

with col_search1:
    st.subheader("📌 Search Site ID")
    site_query = st.text_input("Enter Site ID / Code:", placeholder="e.g., VAR5896, JMH4842", key="site_search").strip()

with col_search2:
    st.subheader("🔗 Search Dependencies & IPs")
    dep_query = st.text_input("Enter Dependent Site ID or IP Address:", placeholder="e.g., Dependent Site, IP, Link", key="dep_search").strip()

st.divider()

# Logic 1: Search Site ID (Loads from Tab 1)
if site_query and not df_site.empty:
    site_col = None
    for col in df_site.columns:
        if col.upper().replace(" ", "").replace("_", "") in ["SITECODE", "SITE", "SITEID"]:
            site_col = col
            break

    if site_col:
        filtered_df = df_site[df_site[site_col].astype(str).str.strip().str.upper() == site_query.upper()]

        if not filtered_df.empty:
            st.success(f"✅ Record Found for Site ID: **{site_query.upper()}**")
            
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

            st.subheader("📋 Site Profile & Technical Data")
            details_df = filtered_df.T.reset_index()
            details_df.columns = ["Field Name", "Details"]
            st.dataframe(details_df, use_container_width=True, hide_index=True)
        else:
            st.warning(f"❌ No record found for Site ID: **{site_query.upper()}**")

# Logic 2: Search Dependencies & IPs (Loads from Tab 2 GID: 1049318638)
elif dep_query and not df_dep.empty:
    mask = df_dep.apply(lambda row: row.astype(str).str.contains(dep_query, case=False, na=False)).any(axis=1)
    filtered_df = df_dep[mask]

    if not filtered_df.empty:
        st.success(f"✅ Found **{len(filtered_df)}** matching records for Dependency / IP: **'{dep_query}'**")
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    else:
        st.warning(f"❌ No matching dependency or IP records found for: **'{dep_query}'**")
