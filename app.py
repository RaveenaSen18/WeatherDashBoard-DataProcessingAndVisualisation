import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from streamlit_folium import st_folium

# ---------- 🌐 Custom Styling ----------
st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.markdown("""
    <style>
        body {
            background-color: #f4f6f9;
        }
        .main {
            padding: 20px;
        }
        .stSelectbox > div {
            background-color: #e3f2fd;
            border-radius: 10px;
        }
        .stDataFrame {
            background-color: white;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
        }
        h1, h2, h3 {
            color: #1e88e5;
        }
    </style>
""", unsafe_allow_html=True)

# ---------- 📁 Load Data ----------
df = pd.read_csv("weather_data.csv", parse_dates=["Date"])

st.title("🌤️ Weather Pattern Analysis Dashboard")

# ---------- 🌍 City Selector ----------
cities = df["City"].unique()
selected_city = st.selectbox("📍 Select a City", cities)

# ---------- 🔎 Filter Data ----------
city_data = df[df["City"] == selected_city]

# ---------- 🧾 Summary Stats ----------
st.markdown("## 📊 Summary Statistics")
st.dataframe(city_data.describe().style.background_gradient(cmap="Blues"))

# ---------- 📈 Weather Trends ----------
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🌡️ Temperature Trend")
    fig1, ax1 = plt.subplots()
    sns.lineplot(data=city_data, x="Date", y="Temperature", ax=ax1, color="tomato")
    ax1.set_title("Temperature Over Time", fontsize=12)
    ax1.set_ylabel("Temperature (°C)")
    ax1.set_xlabel("Date")
    st.pyplot(fig1)

with col2:
    st.markdown("### 🌧️ Rainfall Trend")
    fig2, ax2 = plt.subplots()
    sns.lineplot(data=city_data, x="Date", y="Rainfall", ax=ax2, color="skyblue")
    ax2.set_title("Rainfall Over Time", fontsize=12)
    ax2.set_ylabel("Rainfall (mm)")
    ax2.set_xlabel("Date")
    st.pyplot(fig2)

# ---------- 💧 Humidity ----------
st.markdown("### 💧 Humidity Trend")
fig3, ax3 = plt.subplots()
sns.lineplot(data=city_data, x="Date", y="Humidity", ax=ax3, color="mediumseagreen")
ax3.set_title("Humidity Over Time", fontsize=12)
ax3.set_ylabel("Humidity (%)")
ax3.set_xlabel("Date")
st.pyplot(fig3)

# ---------- 🗺️ City Location Map ----------
st.markdown("## 🗺️ City Location Map")
lat = city_data["Latitude"].iloc[0]
lon = city_data["Longitude"].iloc[0]
m = folium.Map(location=[lat, lon], zoom_start=10)
folium.Marker([lat, lon], tooltip=selected_city).add_to(m)
st_folium(m, width=800, height=400)
