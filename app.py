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
# HIDE STREAMLIT HEADER, TOOLBAR, EDIT & GITHUB ICONS
# ==============================================================================
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            header {visibility: hidden;}
            footer {visibility: hidden;}
            .stAppToolbar {display: none;}
            [data-testid="stHeader"] {display: none;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# ==============================================================================
# AUTHENTICATION CONFIGURATION
# ==============================================================================
SECRET_KEY = "JBSWY3DPEHPK3PXP"
totp = pyotp.TOTP(SECRET_KEY)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Authentication Screen
if not st.session_state.authenticated:
    st.title("🔒 Security Authentication")
    st.write("Please enter the 6-digit passcode from your Microsoft Authenticator app.")

    user_code = st.text_input("Enter 6-Digit Code from Authenticator:", type="password", max_chars=6)

    if st.button("Verify & Login"):
        if totp.verify(user_code.strip()):
            st.session_state.authenticated = True
            st.success("Access Granted!")
            st.rerun()
        else:
            st.error("❌ Invalid Code. Please check your Microsoft Authenticator app.")

    st.stop()

# ==============================================================================
# MAIN APP
# ==============================================================================

st.title("🗼 Site Lookup")
st.caption("Search any Site Code to view complete site details from Google Sheet.")

# Logout Button Top Corner
if st.button("🚪 Logout"):
    st.session_state.authenticated = False
    st.rerun()

# Google Sheet Integration (Tab GID: 1503073211)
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
