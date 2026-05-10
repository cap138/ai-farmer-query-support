import streamlit as st
import requests
import pandas as pd
import datetime
import plotly.express as px
import os
from audio_recorder_streamlit import audio_recorder

# Configuration
st.set_page_config(
    page_title="Kisan Mitra (కిసాన్ మిత్ర) - AI Agri",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Base URL
API_BASE_URL = "http://127.0.0.1:8000"

st.markdown("""
    <style>
    .main {
        background-color: #f0fdf4;
    }
    h1, h2, h3, p, span, div {
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        width: 100%;
        background-color: #16a34a;
        color: white;
        font-size: 24px;
        padding: 15px;
        border-radius: 12px;
    }
    .stButton>button:hover {
        background-color: #15803d;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌾 Kisan Mitra (కిసాన్ మిత్ర) AI")
st.markdown("### **Artificial Intelligence Voice Assistant designed specifically for Telugu Farmers**")
st.markdown("*(తెలుగు రైతుల కోసం ప్రత్యేకంగా రూపొందించబడిన ఆర్టిఫిషియల్ ఇంటెలిజెన్స్ వాయిస్ అసిస్టెంట్)*")

# Check API Health
try:
    health = requests.get(f"{API_BASE_URL}/health", timeout=2).json()
    if health.get("status") == "ok":
        st.sidebar.success("✅ System Online (సిస్టమ్ ఆన్‌లో ఉంది)")
    else:
        st.sidebar.warning("⚠️ System Degraded (సిస్టమ్ నెమ్మదిగా ఉంది)")
except Exception:
    st.sidebar.error("❌ System Offline (సిస్టమ్ ఆఫ్‌లైన్‌లో ఉంది)")

# Sidebar Navigation
page = st.sidebar.radio("Menu Navigation (మెనూ)", [
    "🎙️ Voice Assistant (వాయిస్ అసిస్టెంట్)",
    "🌱 Crop Recommendation (పంట సిఫార్సు)",
    "📈 District Yields (జిల్లా దిగుబడులు)",
    "🛰️ Weather & Soil (వాతావరణం & నేల)",
    "📅 Farming Calendar (వ్యవసాయ క్యాలెండర్)"
])

st.sidebar.markdown("---")
st.sidebar.info("The app works with AI and Satellite Data (యాప్ AI మరియు ఉపగ్రహ డేటాతో పనిచేస్తుంది).")

st.markdown("---")

if page == "🎙️ Voice Assistant (వాయిస్ అసిస్టెంట్)":
    st.header("Get answers via voice for your queries")
    st.write("**(మీ ప్రశ్నలకి వాయిస్ ద్వారా సమాధానం పొందండి)**")
    
    st.markdown("### 🎤 Click the mic button below to speak (క్రింద ఉన్న మైక్ బటన్‌ను నొక్కి మాట్లాడండి):")
    
    # Audio recorder returns bytes
    audio_bytes = audio_recorder(text="Click to turn on mic (మైక్ ఆన్ చేయడానికి క్లిక్ చేయండి)", recording_color="#ef4444", neutral_color="#16a34a", icon_name="microphone", icon_size="3x")
    
    if audio_bytes:
        st.audio(audio_bytes, format="audio/wav")
        st.success("Recording successful. (రికార్డింగ్ పూర్తయింది.)")
        
        if st.button("Submit Voice Query (ప్రశ్నను అడగండి)"):
            with st.spinner("Processing audio... (మీ వాయిస్‌ని వింటున్నాము...)"):
                # Save temporarily
                temp_filename = "temp_query.wav"
                with open(temp_filename, "wb") as f:
                    f.write(audio_bytes)
                    
                # Send to FastAPI endpoint
                try:
                    with open(temp_filename, "rb") as f:
                        files = {"audio_file": (temp_filename, f, "audio/wav")}
                        response = requests.post(f"{API_BASE_URL}/voice_query", files=files)
                        
                    if response.status_code == 200:
                        data = response.json()
                        st.info(f"**You asked (మీరు అడిగింది):** {data.get('transcribed_text')}")
                        st.success(f"**Answer (సమాధానం):**\n\n{data.get('text_response')}")
                        
                        audio_resp_path = data.get("audio_response_path")
                        if audio_resp_path and os.path.exists(audio_resp_path):
                            st.markdown("### 🔊 Listen to Answer (సమాధానం వినండి):")
                            with open(audio_resp_path, "rb") as audio_f:
                                st.audio(audio_f.read(), format="audio/mp3", autoplay=True)
                    else:
                        st.error("Sorry, server error. (క్షమించండి, సర్వర్ సమస్య.)")
                except Exception as e:
                    st.error(f"Connection failed (కనెక్షన్ విఫలమైంది): {e}")
                finally:
                    if os.path.exists(temp_filename):
                        os.remove(temp_filename)

elif page == "🌱 Crop Recommendation (పంట సిఫార్సు)":
    st.header("Find the best crop for your soil")
    st.write("**(మీ నేలకి ఏ పంట మంచిదో తెలుసుకోండి)**")
    
    col1, col2 = st.columns(2)
    with col1:
        n = st.number_input("Nitrogen (N) / నత్రజని", value=50.0)
        p = st.number_input("Phosphorus (P) / భాస్వరం", value=50.0)
        k = st.number_input("Potassium (K) / పొటాషియం", value=50.0)
    with col2:
        ph = st.number_input("Soil pH (నేల pH)", value=6.5)
        temp = st.number_input("Temperature °C (ఉష్ణోగ్రత)", value=30.0)
        hum = st.number_input("Humidity % (తేమ)", value=60.0)
        rain = st.number_input("Rainfall mm (వర్షపాతం)", value=100.0)
        
    if st.button("Recommend Crop (పంటను సూచించు)"):
        with st.spinner("Analyzing... (విశ్లేషిస్తున్నాము...)"):
            payload = {"n": n, "p": p, "k": k, "temperature": temp, "humidity": hum, "ph": ph, "rainfall": rain}
            try:
                response = requests.post(f"{API_BASE_URL}/crop-recommendation", json=payload)
                if response.status_code == 200:
                    crop = response.json().get("recommended_crop", "Unknown")
                    st.success(f"### 🏆 Best Crop (ఉత్తమ పంట): **{crop.upper()}**")
                else:
                    st.error("Error (లోపం)")
            except Exception as e:
                st.error("Server connection failed (సర్వర్ కలవలేదు)")

elif page == "📈 District Yields (జిల్లా దిగుబడులు)":
    st.header("Top crops in your District")
    st.write("**(మీ జిల్లాలో అత్యుత్తమ పంటలు - Uses real AP/Telangana Government Historical Data)**")
    
    district = st.selectbox("Select District (జిల్లాను ఎంచుకోండి)", [
        "East Godavari", "Guntur", "Krishna", "West Godavari", "Chittoor", "Anantapur",
        "Hyderabad", "Karimnagar", "Khammam", "Nizamabad", "Warangal"
    ])
    
    if st.button("Forecast Yield (దిగుబడి అంచనా వేయండి)"):
        with st.spinner("Fetching real statistics... (డేటాను పొందుతున్నాము...)"):
            try:
                response = requests.get(f"{API_BASE_URL}/district-crop-forecast", params={"district": district})
                if response.status_code == 200:
                    data = response.json()
                    st.caption(f"Source (ఆధారం): {data.get('data_source')}")
                    
                    recs = data.get("top_recommendations", [])
                    df = pd.DataFrame(recs)
                    # Translate columns for chart
                    df.columns = ["Crop (పంట)", "Yield Tons/Ha (దిగుబడి)"]
                    
                    fig = px.bar(df, x='Crop (పంట)', y='Yield Tons/Ha (దిగుబడి)', 
                                 title="Average Yield in Tons (సగటు దిగుబడి) - " + district,
                                 color='Crop (పంట)', text_auto=True)
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error("Data fetch failed (డేటా రాలేదు)")
            except Exception as e:
                st.error("Server failed (సర్వర్ కలవలేదు)")

elif page == "🛰️ Weather & Soil (వాతావరణం & నేల)":
    st.header("Live Weather & Soil Moisture")
    st.write("**(వాతావరణం మరియు నేల తేమ - Real-time API data from Open-Meteo)**")
    
    col1, col2 = st.columns(2)
    with col1:
        lat = st.number_input("Latitude (అక్షాంశం)", value=16.3067, format="%.4f") # Default Gunturish
    with col2:
        lon = st.number_input("Longitude (రేఖాంశం)", value=80.4365, format="%.4f")
        
    if st.button("Check Soil Health (నేల ఆరోగ్యం చెక్ చేయండి)"):
        with st.spinner("Fetching satellite data... (ఉపగ్రహ డేటాను పొందుతున్నాము...)"):
            try:
                response = requests.get(f"{API_BASE_URL}/crop-health", params={"lat": lat, "lon": lon})
                if response.status_code == 200:
                    data = response.json()
                    
                    ndvi = data.get('ndvi_score', 0)
                    health_status = data.get('crop_health', '')
                    action = data.get('recommended_action', '')
                    
                    st.markdown(f"### Moisture Index (తేమ స్కోరు): `{ndvi}` / 1.0")
                    st.progress(ndvi)
                    
                    if ndvi >= 0.7:
                        st.success(f"**Status (తాజా స్థితి):** {health_status}")
                    elif ndvi >= 0.4:
                        st.info(f"**Status (తాజా స్థితి):** {health_status}")
                    else:
                        st.error(f"**Status (తాజా స్థితి):** {health_status}")
                        
                    st.warning(f"**Recommendation (సూచన):** {action}")
                else:
                    st.error("Fetch failed (డేటా రాలేదు)")
            except Exception as e:
                st.error("Server connection failed (సర్వర్ కలవలేదు)")

elif page == "📅 Farming Calendar (వ్యవసాయ క్యాలెండర్)":
    st.header("Smart Crop Calendar")
    st.write("**(మీ పంట క్యాలెండర్ - Get your step-by-step farming schedule based on sowing date)**")
    
    col1, col2 = st.columns(2)
    with col1:
        crop_cal = st.selectbox("Crop Types (పంట)", ["Rice (వరి)", "Cotton (పత్తి)", "Mirchi (మిర్చి)", "Sugarcane (చెరకు)"])
        # Map back to english for API
        if "Rice" in crop_cal: api_crop = "Rice"
        elif "Cotton" in crop_cal: api_crop = "Cotton"
        elif "Sugarcane" in crop_cal: api_crop = "Sugarcane"
        else: api_crop = "Tomato" # Fallback
            
        location = st.text_input("Village/Location (ఊరు)", "Guntur")
    with col2:
        sowing_date = st.date_input("Sowing Date (విత్తే తేదీ)", datetime.date.today())
        
    if st.button("Generate Calendar (క్యాలెండర్ పొందండి)"):
        with st.spinner("Generating calendar... (క్యాలెండర్ సిద్ధం చేస్తున్నాము...)"):
            payload = {
                "crop": api_crop,
                "location": location,
                "sowing_date": sowing_date.strftime("%Y-%m-%d")
            }
            try:
                response = requests.post(f"{API_BASE_URL}/generate-farming-calendar", json=payload)
                if response.status_code == 200:
                    data = response.json()
                    st.success(f"Estimated Harvest (అంచనా వేసిన కోత తేదీ): **{data.get('estimated_harvest_date')}**")
                    
                    schedule = data.get("smart_schedule", [])
                    df = pd.DataFrame(schedule)
                    df.columns = ["Date (తేదీ)", "Growth Stage (దశ)", "Recommended Action (సూచన)"]
                    st.table(df)
                else:
                    st.error("Data fetch failed (డేటా రాలేదు)")
            except Exception as e:
                st.error("Server connection failed (సర్వర్ కలవలేదు)")
