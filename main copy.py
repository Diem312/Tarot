# streamlit run app\app.py

import streamlit as st
from PIL import Image
from app.llm_reader import LLMReader
from app.config import GROQ_API_KEY

import os
import importlib

# Reload modules
from app import ai_reader
importlib.reload(ai_reader)

from app import tarot_engine
importlib.reload(tarot_engine)


from app.ai_reader import AIReader
from app.tarot_engine import TarotEngine

# ==========================
# CẤU HÌNH
# ==========================

JSON_PATH = r"F:\tarot\data\tarot_images.json"
CARDS_DIR = r"F:\tarot\cards"

# ==========================
# LOAD ENGINE
# ==========================

reader = AIReader()
engine = TarotEngine(JSON_PATH)
llm_reader = LLMReader(GROQ_API_KEY)

# ==========================
# SESSION STATE
# ==========================

if "spread_type" not in st.session_state:
    st.session_state.spread_type = "three_card"

if "cards" not in st.session_state:
    st.session_state.cards = engine.draw_spread("three_card")

# ==========================
# GIAO DIỆN
# ==========================

st.set_page_config(page_title="Tarot Reader", page_icon="🔮", layout="wide")
st.title("🔮 Tarot tâm linh")

spread_options = {
    "one_card": "🃏 1 Lá",
    "three_card": "🔮 3 Lá (Quá khứ - Hiện tại - Tương lai)",
    "five_card": "⭐ 5 Lá (Chi tiết)",
    "celtic_cross": "🕉️ Celtic Cross (10 Lá)",
    "horseshoe": "🏇 Horseshoe (7 Lá)"
}

# ==========================
# CÂU HỎI NGƯỜI DÙNG
# ==========================

question = st.text_input(
    "❓ Câu hỏi của bạn",
    placeholder="Ví dụ: Tôi có nên đổi việc không?"
)


selected_spread = st.selectbox(
    "Chọn cách trải bài:",
    options=list(spread_options.keys()),
    format_func=lambda x: spread_options[x],
    key="spread_select"
)

# Tự động bốc bài mới khi đổi loại trải bài
if selected_spread != st.session_state.spread_type:
    st.session_state.spread_type = selected_spread
    st.session_state.cards = engine.draw_spread(selected_spread)
    st.rerun()

# ==========================
# BỐC BÀI MỚI
# ==========================

if st.button("🔮 Bốc bài mới", type="primary"):
    st.session_state.cards = engine.draw_spread(selected_spread)

cards = st.session_state.cards

# ==========================
# HIỂN THỊ BÀI
# ==========================

st.subheader(f"Trải bài: {spread_options[selected_spread]}")

num_cols = min(5, len(cards))
cols = st.columns(num_cols)

for i, item in enumerate(cards):
    with cols[i % num_cols]:
        card = item["card"]
        path = os.path.join(CARDS_DIR, card["img"])
        img = Image.open(path)
        if item.get("reversed"):
            img = img.rotate(180)
        
        st.image(img, width=180)
        badge = "🔄 Ngược" if item.get("reversed") else "⬆ Xuôi"
        st.markdown(f"**{badge}**")
        st.caption(card["name_vi"])

st.divider()
# st.header("🔮 Diễn giải trải bài")

with st.spinner(
    "🔮 Đang giải bài..."
):

    result = llm_reader.interpret(
        question,
        cards
    )
st.markdown(result)