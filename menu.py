import streamlit as st
import random

st.set_page_config(page_title="MealPick AI", page_icon="🍽️", layout="centered")

foods = [
    {"name": "로제 파스타 🍝", "category": "양식", "tags": ["특별하게", "데이트", "가볍게"], "price": "15,000원 ~ 22,000원", "allergy": ["우유", "밀"], "image": "https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?q=80&w=1200&auto=format&fit=crop", "reason": "부드럽고 분위기 있는 데이트 메뉴예요."},
    {"name": "삼겹살 🥓", "category": "한식", "tags": ["든든하게", "친구", "가족", "데이트"], "price": "18,000원 ~ 25,000원", "allergy": [], "image": "https://images.unsplash.com/photo-1529193591184-b1d58069ecdd?q=80&w=1200&auto=format&fit=crop", "reason": "실패 확률이 낮고 든든하게 먹기 좋은 메뉴예요."},
    {"name": "초밥 🍣", "category": "일식", "tags": ["특별하게", "데이트", "가볍게"], "price": "20,000원 ~ 35,000원", "allergy": ["생선"], "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?q=80&w=1200&auto=format&fit=crop", "reason": "깔끔하고 고급스러운 분위기에 잘 어울려요."},
    {"name": "마라탕 🌶️", "category": "중식", "tags": ["매콤하게", "친구", "든든하게"], "price": "10,000원 ~ 18,000원", "allergy": ["땅콩"], "image": "https://images.unsplash.com/photo-1515003197210-e0cd71810b5f?q=80&w=1200&auto=format&fit=crop", "reason": "매콤한 음식이 당길 때 좋은 메뉴예요."},
    {"name": "떡볶이 🍢", "category": "분식", "tags": ["저렴하게", "혼밥", "매콤하게", "친구"], "price": "5,000원 ~ 9,000원", "allergy": ["밀"], "image": "https://images.unsplash.com/photo-1635363638580-c2809d049eee?q=80&w=1200&auto=format&fit=crop", "reason": "가볍고 저렴하게 먹기 좋은 메뉴예요."},
    {"name": "팬케이크 🥞", "category": "디저트", "tags": ["가볍게", "데이트", "특별하게"], "price": "8,000원 ~ 15,000원", "allergy": ["계란", "우유", "밀"], "image": "https://images.unsplash.com/photo-1528207776546-365bb710ee93?q=80&w=1200&auto=format&fit=crop", "reason": "달달하고 귀여운 감성 카페 메뉴예요."},
    {"name": "김치찌개 🍲", "category": "한식", "tags": ["든든하게", "혼밥", "저렴하게"], "price": "8,000원 ~ 11,000원", "allergy": ["대두"], "image": "https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?q=80&w=1200&auto=format&fit=crop", "reason": "따뜻하고 든든한 한 끼로 좋아요."},
    {"name": "브런치 플레이트 🥐", "category": "양식", "tags": ["가볍게", "데이트", "특별하게"], "price": "14,000원 ~ 24,000원", "allergy": ["계란", "우유", "밀"], "image": "https://images.unsplash.com/photo-1533089860892-a7c6f0a88666?q=80&w=1200&auto=format&fit=crop", "reason": "밝고 산뜻한 분위기의 식사에 잘 어울려요."}
]

st.markdown("""
<style>
.stApp {
    background: #e7e1d8;
}

.block-container {
    max-width: 820px;
    padding-top: 45px;
}

.main-title {
    text-align: center;
    font-size: 44px;
    font-weight: 900;
    color: #5d4a3d;
}

.sub-title {
    text-align: center;
    font-size: 17px;
    color: #6f5d50;
    margin-bottom: 35px;
}

.input-card, .result-card {
    background: #f4efe8;
    border: 1px solid #d7cabc;
    border-radius: 24px;
    padding: 28px;
    box-shadow: 0 8px 24px rgba(80, 60, 40, 0.08);
    margin-bottom: 25px;
}

label, .stMarkdown, p {
    color: #4d4038 !important;
}

div[data-baseweb="select"] > div {
    background-color: #fbf8f2 !important;
    color: #3f342e !important;
    border: 1px solid #cbbdad !important;
    border-radius: 12px !important;
}

div[data-baseweb="select"] span {
    color: #3f342e !important;
}

div[data-baseweb="popover"] {
    background-color: #fbf8f2 !important;
}

li[role="option"] {
    background-color: #fbf8f2 !important;
    color: #3f342e !important;
}

li[role="option"]:hover {
    background-color: #e6d9ca !important;
}

.stButton button {
    background: #6d5c50 !important;
    color: white !important;
    border-radius: 12px !important;
    border: none !important;
    height: 48px;
    font-size: 17px;
    font-weight: 700;
}

.stButton button:hover {
    background: #5a4b41 !important;
    color: white !important;
}

.result-title {
    color: #5d4a3d;
    font-size: 36px;
    font-weight: 900;
    margin-bottom: 10px;
}

.result-reason {
    font-size: 20px;
    color: #4d4038;
    margin-bottom: 22px;
}

.info-box {
    background-color: #e9dfd2;
    border-radius: 18px;
    padding: 18px;
    margin-top: 14px;
    color: #3d312c;
    font-size: 18px;
}

.warning-box {
    background-color: #ead8d4;
    border-radius: 18px;
    padding: 18px;
    margin-top: 14px;
    color: #3d312c;
    font-size: 18px;
}

.small-title {
    font-size: 20px;
    font-weight: 800;
    color: #5d4a3d;
    margin-bottom: 8px;
}

img {
    border-radius: 22px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>🍽️ MealPick AI</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>오늘 뭐 먹지? 선택장애를 해결해주는 따뜻한 메뉴 추천기</div>", unsafe_allow_html=True)


situation = st.selectbox("🍴 누구와 먹나요?", ["혼밥", "친구", "데이트", "가족"])
mood = st.selectbox("💭 오늘 기분은?", ["든든하게", "가볍게", "매콤하게", "특별하게", "저렴하게"])
category = st.selectbox("🌎 음식 종류", ["한식", "중식", "일식", "양식", "분식", "디저트"])
allergy = st.multiselect("⚠️ 알레르기가 있다면 선택해주세요", ["계란", "우유", "밀", "땅콩", "갑각류", "생선", "대두"])

recommend_button = st.button("🎲 메뉴 추천받기", use_container_width=True)



if recommend_button:
    candidates = []

    for food in foods:
        if food["category"] != category:
            continue

        if situation not in food["tags"] and mood not in food["tags"]:
            continue

        has_allergy = False
        for item in allergy:
            if item in food["allergy"]:
                has_allergy = True

        if not has_allergy:
            candidates.append(food)

    if candidates:
        choice = random.choice(candidates)

        if len(choice["allergy"]) == 0:
            allergy_text = "특별히 표시된 알레르기 성분 없음"
        else:
            allergy_text = ", ".join(choice["allergy"])

        st.image(choice["image"], use_container_width=True)

        st.markdown("<div class='result-card'>", unsafe_allow_html=True)

        st.markdown(f"<div class='result-title'>{choice['name']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-reason'>💬 {choice['reason']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='info-box'><div class='small-title'>💰 예상 가격대</div>{choice['price']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='warning-box'><div class='small-title'>⚠️ 알레르기 유발 성분</div>{allergy_text}</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        if situation == "데이트":
            st.success("💕 데이트에 잘 어울리는 메뉴예요!")

    else:
        st.error("조건에 맞는 메뉴가 없어요 😢 알레르기나 음식 종류를 바꿔서 다시 추천받아보세요.")