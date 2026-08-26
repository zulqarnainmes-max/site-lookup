import streamlit as st

# Farz karein aap ke paas latitude aur longitude variables mein variables hain:
latitude = 25.3960  # Example data (Apne data variable ka naam yahan likhein)
longitude = 68.3578 # Example data

# Google Maps ka direct directional URL banane ka tareeqah:
maps_url = f"https://www.google.com/maps/search/?api=1&query={latitude},{longitude}"

# Upar konay (top right) ya result card ke andar button dikhane ke liye:
col1, col2 = st.columns([3, 1])

with col1:
    st.success("Site details loaded successfully!")
    # Yahan aap apna baqi data / table show kar rahe honge

with col2:
    # "Go to Map" button / link
    st.markdown(
        f"""
        <a href="{maps_url}" target="_blank" style="
            display: inline-block;
            padding: 8px 12px;
            background-color: #4285F4;
            color: white;
            text-align: center;
            text-decoration: none;
            font-size: 14px;
            font-weight: bold;
            border-radius: 4px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        ">📍 Go to Map</a>
        """,
        unsafe_allow_html=True
    )
