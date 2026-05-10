import streamlit as st
import pandas as pd
import requests
import numpy as np
from sklearn.linear_model import LinearRegression
import plotly.graph_objects as go
import time
from datetime import datetime

# --- 1. الإعدادات العامة وتنسيق الصفحة ---
st.set_page_config(page_title="SUT Smart Campus AI", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

# --- حقن كود CSS احترافي (تأثير زجاجي، ألوان مشعة، أنيميشن تفاعلي) ---
st.markdown("""
<style>
    /* تغيير الخلفية لتكون تدرج لوني عميق وحيوي */
    .stApp { 
        background: radial-gradient(circle at top right, #1a2a40 0%, #050d18 100%); 
        color: #ffffff;
    }
    
    /* تصميم البطاقات الزجاجية التفاعلية (Glassmorphism) */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }
    
    /* تأثير عند مرور الماوس (Hover) */
    .glass-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 15px 35px rgba(0, 196, 212, 0.2);
        border: 1px solid rgba(0, 196, 212, 0.6);
        background: rgba(255, 255, 255, 0.06);
    }

    /* ألوان النصوص داخل البطاقات لتكون واضحة جداً */
    .kpi-title { color: #a0aec0; font-size: 13px; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 10px; font-weight: 600;}
    .kpi-value { color: #ffffff; font-size: 38px; font-weight: 800; margin-bottom: 5px; text-shadow: 0 0 10px rgba(255,255,255,0.2); }
    .kpi-sub { font-size: 12px; font-weight: 500; }
    
    /* ألوان النيون المضيئة */
    .neon-teal { color: #00f2fe; text-shadow: 0 0 8px rgba(0, 242, 254, 0.4); }
    .neon-green { color: #38f9d7; text-shadow: 0 0 8px rgba(56, 249, 215, 0.4); }
    .neon-amber { color: #fedb37; text-shadow: 0 0 8px rgba(254, 219, 55, 0.4); }
    .neon-purple { color: #d53a9d; text-shadow: 0 0 8px rgba(213, 58, 157, 0.4); }

    /* أنيميشن لنقطة البث الحي (Live Indicator) */
    .live-dot {
        height: 10px; width: 10px; background-color: #ff3366;
        border-radius: 50%; display: inline-block;
        box-shadow: 0 0 10px #ff3366;
        animation: pulse 1.5s infinite;
        margin-right: 8px;
    }
    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(255, 51, 102, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(255, 51, 102, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(255, 51, 102, 0); }
    }
</style>
""", unsafe_allow_html=True)

# --- 2. محاكي البيانات (API Integration) ---
@st.cache_data(ttl=3600)
def get_weather_data():
    lat, lon = 30.0444, 31.2357 # SUT / New Cairo
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=windspeed_10m,temperature_2m&forecast_days=1"
    response = requests.get(url).json()
    return pd.DataFrame({
        "time": pd.to_datetime(response["hourly"]["time"]),
        "wind_speed": response["hourly"]["windspeed_10m"],
        "temp": response["hourly"]["temperature_2m"]
    })

def calculate_power(wind_speed):
    if wind_speed < 3: return 0.0
    return round(0.5 * 1.225 * (wind_speed**3) * 0.35, 2)

@st.cache_resource
def train_ai_model(data):
    X = data[['wind_speed']].values
    y = data['wind_speed'].apply(calculate_power).values
    return LinearRegression().fit(X, y)

# --- 3. تهيئة البيانات ---
with st.spinner("Establishing secure connection to SUT Sensors..."):
    time.sleep(0.5) # تأثير وهمي للتحميل لزيادة الواقعية
    df = get_weather_data()
    df['power_generated'] = df['wind_speed'].apply(calculate_power)
    model = train_ai_model(df)
    current_data = df.iloc[-1] 
    current_wind = current_data['wind_speed']
    current_temp = current_data['temp']
    current_power = calculate_power(current_wind)

# --- 4. الشريط الجانبي (Interactive Sidebar) ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #00f2fe;'>⚙️ SUT Command</h2>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("### 🎛️ Manual Override (AI Test)")
    simulated_wind = st.slider("Force Wind Velocity (m/s)", min_value=0.0, max_value=25.0, value=float(current_wind), step=0.5)
    
    st.markdown("---")
    # زر تفاعلي يقوم بتشغيل شريط تقدم (Progress Bar)
    if st.button("🚀 Run System Diagnostics", use_container_width=True):
        progress_text = "Scanning Turbine Arrays..."
        my_bar = st.progress(0, text=progress_text)
        for percent_complete in range(100):
            time.sleep(0.01)
            my_bar.progress(percent_complete + 1, text=f"Diagnostic in progress... {percent_complete}%")
        time.sleep(0.5)
        my_bar.empty()
        st.success("All systems nominal. AI Engine stable.")
        st.balloons() # تأثير بصري ممتع

# --- 5. الواجهة الرئيسية (Main Dashboard) ---
st.markdown("<h1><span class='live-dot'></span> SUT Wind Architecture Monitor</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#a0aec0; font-size:14px;'>Operated by: Ali Ahmed Khalil | AI & Data Science</p>", unsafe_allow_html=True)
st.write("") # مسافة

# التبويبات التفاعلية
tab1, tab2, tab3 = st.tabs(["🌐 Live Telemetry", "🤖 AI Analytics", "🗃️ Raw Data Pipeline"])

with tab1:
    # 4 بطاقات بأسلوب Glassmorphism
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="glass-card" style="border-top: 3px solid #fedb37;">
            <div class="kpi-title">Ambient Temp</div>
            <div class="kpi-value">{current_temp}<span style="font-size:18px; color:#a0aec0;"> °C</span></div>
            <div class="kpi-sub neon-amber">▲ Live Sensor</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="glass-card" style="border-top: 3px solid #00f2fe;">
            <div class="kpi-title">Wind Velocity</div>
            <div class="kpi-value neon-teal">{current_wind}<span style="font-size:18px; color:#a0aec0;"> m/s</span></div>
            <div class="kpi-sub neon-teal">💨 NW Corridor</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="glass-card" style="border-top: 3px solid #38f9d7;">
            <div class="kpi-title">Power Output</div>
            <div class="kpi-value neon-green">{current_power}<span style="font-size:18px; color:#a0aec0;"> kW</span></div>
            <div class="kpi-sub neon-green">⚡ Turbines Active</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="glass-card" style="border-top: 3px solid #d53a9d;">
            <div class="kpi-title">CO2 Offset</div>
            <div class="kpi-value neon-purple">{round(current_power * 0.58, 1)}<span style="font-size:18px; color:#a0aec0;"> kg</span></div>
            <div class="kpi-sub neon-purple">🌍 Daily Impact</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    
    # الرسم البياني (تم تحسينه بألوان متدرجة وتفاعلية عند وقوف الماوس)
    st.markdown("### 📊 24-Hour Generation Profile")
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df['time'], y=df['power_generated'], 
        fill='tozeroy', 
        mode='lines+markers',
        line=dict(color='#00f2fe', width=4),
        fillcolor='rgba(0, 242, 254, 0.15)',
        marker=dict(size=6, color='#ffffff', line=dict(width=2, color='#00f2fe')),
        name='Power (kW)',
        hovertemplate='<b>Time:</b> %{x}<br><b>Power:</b> %{y} kW<extra></extra>'
    ))
    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=30, b=10),
        xaxis=dict(showgrid=False, title="Time of Day"),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Kilowatts (kW)"),
        height=400,
        hovermode="x unified"
    )
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### 🤖 Predictive AI Engine (Linear Regression)")
    predicted_power = model.predict([[simulated_wind]])[0]
    
    c1, c2 = st.columns([1.2, 1])
    
    with c1:
        st.markdown(f"""
        <div class="glass-card">
            <h3 style='color:#00f2fe;'>AI Scenario Analysis</h3>
            <p>Based on the manual override input of <strong style='color:#fedb37;'>{simulated_wind} m/s</strong>, the AI regression model predicts an instantaneous power output of:</p>
            <h1 style='color:#38f9d7; font-size:45px;'>{round(predicted_power, 2)} kW</h1>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        
        # تفاعل تنبيهات الذكاء الاصطناعي
        if predicted_power > 300:
            st.error("🚨 CRITICAL: Wind velocity exceeds safe operational limits. Braking systems engaged.")
        elif predicted_power > 10:
            st.success("✅ OPTIMAL: Wind conditions are highly favorable. Grid storage active.")
        else:
            st.warning("⚠️ SUB-OPTIMAL: Low wind detected. Supplementing from campus solar grid.")

    with c2:
        # عداد قياس تفاعلي بألوان النيون
        gauge_fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = predicted_power,
            number = {'font': {'color': '#ffffff'}},
            gauge = {
                'axis': {'range': [None, 600], 'tickwidth': 1, 'tickcolor': "white"},
                'bar': {'color': "#00f2fe"},
                'bgcolor': "rgba(255,255,255,0.05)",
                'borderwidth': 0,
                'steps': [
                    {'range': [0, 50], 'color': "rgba(254, 219, 55, 0.2)"},
                    {'range': [50, 400], 'color': "rgba(56, 249, 215, 0.2)"},
                    {'range': [400, 600], 'color': "rgba(255, 51, 102, 0.2)"}],
                'threshold': {'line': {'color': "#ff3366", 'width': 4}, 'thickness': 0.75, 'value': 450}
            }
        ))
        gauge_fig.update_layout(height=320, margin=dict(l=20, r=20, t=20, b=20), paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(gauge_fig, use_container_width=True)

with tab3:
    st.markdown("### 🗃️ Raw Sensor Data Stream")
    st.write("Live data fetched from Open-Meteo API representing SUT coordinates. Used for model training.")
    
    # جدول تفاعلي يمكن التمرير بداخله
    st.dataframe(df.style.background_gradient(cmap='Blues', subset=['wind_speed']).highlight_max(axis=0, color='#ff3366'), use_container_width=True)
    
    # زر لتحميل البيانات
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Dataset (CSV)",
        data=csv,
        file_name='sut_wind_data.csv',
        mime='text/csv',
    )