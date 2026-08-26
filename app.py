import streamlit as st
import pandas as pd
import pyotp

# Web App Configuration
st.set_page_config(
    page_title="Site Lookup",
    page_icon="🗼",
    layout="centered"
)

# ==============================================================================
# HIDE TOOLBAR & CUSTOM CENTERED CARD UI (GLASSMORPHISM DESIGN)
# ==============================================================================
custom_css = """
<style>
/* Hide default header, footer, toolbar */
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.stAppToolbar {display: none;}
[data-testid="stHeader"] {display: none;}

/* Center the layout vertically and horizontally */
.main .block-container {
    max-width: 450px !important;
    padding-top: 5rem !important;
    padding-bottom: 2rem !important;
}

/* Glassmorphism Card Style */
div[data-testid="stVerticalBlock"] > div:has(div.login-card) {
    background: rgba(255, 255, 255, 0.07);
    border-radius: 16px;
    padding: 30px;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.15);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    text-align: center;
}

/* Custom Text and Input styling */
h1 {
    font-size: 26px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    margin-bottom: 10px !important;
}

.stButton>button {
    width: 100% !important;
    background-color: #4A526D !important;
    color: white !important;
    border-radius: 8px !important;
    height: 45px !important;
    font-weight: bold !important;
    border: none !important;
    margin-top: 15px !important;
}

.stButton>button:hover {
    background-color: #5C6687 !important;
    color: white !important;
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
    st.markdown('<div class="login-card"></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<h2 style='text-align: center; margin-bottom: 0;'>👤</h2>", unsafe_allow_html=True)
    
    st.markdown("<h1 style='text-align: center;'>MEMBER LOGIN</h1>", unsafe_allow_html=True)
    st.caption("<p style='text-align: center; color: #b0b3b8;'>Enter your 6-Digit Authenticator Code</p>", unsafe_allow_html=True)

    user_code = st.text_input("Passcode", type="password", max_chars=6, placeholder="6-Digit Passcode", label_visibility="collapsed")

    if st.button("LOGIN"):
        if totp.verify(user_code.strip()):
            st.session_state.authenticated = True
            st.success("Access Granted!")
            st.rerun()
        else:
            st.error("❌ Invalid Code")

    st.stop()

# ==============================================================================
# MAIN APP
# ==============================================================================

st.title("🗼 Site Lookup")
st.caption("Search any Site Code to view complete site details from Google Sheet.")

if st.button("🚪 Logout"):
    st.session_state.authenticated = False
    st.rerun()

SHEET_ID = "1K63F_x1GYxsy1YalxUbogeGnvylOcTQCXY0acMHrQ7A"
GID = "1503073211"
GOOGLE_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID}"

@st.cache_data(ttl=10)
def load_data():
    try:
        df = pd.read_csv(GOOGLE_SHEET_URL)
        df.columns = df.columns.astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"Error loading Google Sheet: {e}")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    site_col = None
    for col in df.columns:
        if col.upper().replace(" ", "").replace("_", "") in ["SITECODE", "SITE"]:
            site_col = col
            break

    if site_col:
        search_query = st.text_input("🔍 Search SITE CODE (e.g., VAR5896, JMH4842, HGW9704):", "").strip()

        if search_query:
            filtered_df = df[df[site_col].astype(str).str.strip().str.upper() == search_query.upper()]

            if not filtered_df.empty:
                st.success(f"✅ Record Found for Site: **{search_query.upper()}**")
                
                site_info = filtered_df.iloc[0]
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric(label="Site Code", value=str(site_info.get(site_col, 'N/A')))
                with col2:
                    st.metric(label="Vendor", value=str(site_info.get('Vendor', 'N/A')))
                with col3:
                    st.metric(label="City", value=str(site_info.get('cityname', 'N/A')))
                with col4:
                    st.metric(label="MBU", value=str(site_info.get('MBU#', 'N/A')))

                st.divider()
                st.subheader("📋 Complete Site Profile")
                
                details_df = filtered_df.T.reset_index()
                details_df.columns = ["Field Name", "Details"]
                st.dataframe(details_df, use_container_width=True, hide_index=True)

            else:
                st.warning(f"❌ No record found for SITE CODE: **{search_query.upper()}**")
    else:
        st.error("Could not locate 'SITE CODE' column in the sheet.")
else:
    st.info("💡 Please ensure Google Sheet access is set to 'Anyone with the link can view'.")
