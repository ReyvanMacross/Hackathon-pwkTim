# app.py
import streamlit as st
from multi_tool_agent.agent import get_weather_indonesia

st.title("Chatbot Cek Cuaca Indonesia 🌦️")

city = st.text_input("Ketik nama kota:")

if city:
    result = get_weather_indonesia(city)
    if result["status"] == "success":
        st.success(result["report"])
    else:
        st.error(result["error_message"])
