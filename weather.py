import streamlit as st
import requests

# 페이지 설정
st.set_page_config(page_title="우리 학교 운동장 요정", page_icon="🧚")

# --- 설정 (선생님의 API 키를 꼭 넣어주세요!) ---
API_KEY = "여기_따옴표_안에_선생님_API키를_넣으세요"
CITY = "Daejeon" 

def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric&lang=kr"
    response = requests.get(url)
    return response.json()

st.title("🧚 운동장 요정의 과학 판정소")
st.write("우리 학교 운동장에서 지금 놀아도 될까요?")

data = get_weather()

# 데이터 확인 및 화면 표시
if data.get("main"):
    temp = data["main"]["temp"]
    weather_desc = data["weather"][0]["description"]
    
    col1, col2 = st.columns(2)
    col1.metric("현재 기온", f"{temp} °C")
    col2.metric("날씨 상태", weather_desc)
    
    if temp > 30 or temp < 5:
        st.warning("⚠️ 지금은 실내 활동을 권장해요!")
    else:
        st.success("✅ 지금은 운동장에서 놀기 딱 좋아요!")
else:
    st.error("기상청 데이터를 가져오지 못했어요. API 키 활성화를 기다려주세요.")