# streamlit run main.py
import streamlit as st
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
# from app.config import GROQ_API_KEY

from app.llm_reader import LLMReader
from app.tarot_engine import TarotEngine

# UI Modules
from ui.components import apply_custom_css
from ui.card_grid import display_spread
from ui.result_tabs import display_results
from ui.sidebar import display_sidebar

# ==========================
# CẤU HÌNH
# ==========================
# JSON_PATH = r"F:\tarot\data\tarot_images.json"
# CARDS_DIR = r"F:\tarot\cards"

JSON_PATH = os.path.join(
    BASE_DIR,
    "data",
    "tarot_images.json"
)

CARDS_DIR = os.path.join(
    BASE_DIR,
    "cards"
)

# ==========================
# KHỞI TẠO
# ==========================
engine = TarotEngine(JSON_PATH)
llm_reader = LLMReader(GROQ_API_KEY)

# ==========================
# SESSION STATE
# ==========================
if "spread_type" not in st.session_state:
    st.session_state.spread_type = None
if "cards" not in st.session_state:
    st.session_state.cards = []
if "interpretation" not in st.session_state:
    st.session_state.interpretation = None
if "last_drawn_spread" not in st.session_state:
    st.session_state.last_drawn_spread = None

# ==========================
# GIAO DIỆN
# ==========================
st.set_page_config(page_title="Tarot Linh Tinh", page_icon="🔮", layout="wide")
apply_custom_css()

st.title("🔮 Tarot Linh Tinh")
# st.markdown("### Hệ thống bói bài Tarot thông minh bằng AI")

display_sidebar()

col1, col2 = st.columns([3, 2])

with col1:
    question = st.text_input(
        "❓ Câu hỏi của bạn",
        placeholder="Ví dụ: Tôi có nên đổi việc không? Tương lai tình cảm của tôi ra sao?",
        key="question_input"
    )

    spread_options = {
        "one_card": "🃏 1 Lá Bài",
        "three_card": "🔮 3 Lá (Quá khứ - Hiện tại - Tương lai)",
        "five_card": "⭐ 5 Lá (Chi tiết)",
        "celtic_cross": "🕉️ Celtic Cross (10 Lá)",
        "horseshoe": "🏇 Horseshoe (7 Lá)"
    }

    selected_spread = st.selectbox(
        "Chọn kiểu trải bài:",
        options=[""] + list(spread_options.keys()),
        format_func=lambda x: "Chọn kiểu trải bài" if x == "" else spread_options.get(x, ""),
        key="spread_select"
    )

    # Nút bốc bài mới
    if st.button("🔮 Bốc Bài", type="primary", use_container_width=True):
        if not selected_spread or selected_spread == "":
            st.error("❌ Vui lòng chọn kiểu trải bài trước!")
        elif not question or question.strip() == "":
            st.error("❌ Vui lòng nhập câu hỏi trước khi bốc bài!")
        else:
            st.session_state.spread_type = selected_spread
            st.session_state.cards = engine.draw_spread(selected_spread)
            st.session_state.interpretation = None
            st.session_state.last_drawn_spread = selected_spread
            st.success("✅ Đã bốc bài thành công!")
            st.rerun()

    # Hiển thị trải bài (chỉ khi đã bốc)
    if st.session_state.cards:
        st.subheader(f"📋 Trải bài: {spread_options.get(st.session_state.spread_type, '')}")
        display_spread(st.session_state.cards, CARDS_DIR)
    else:
        st.info("👆 Vui lòng nhập câu hỏi và chọn kiểu trải bài, sau đó nhấn **Bốc Bài**.")

with col2:
    st.subheader("🔮 Diễn Giải")
    
    if st.button("✨ Giải Bài", type="secondary", use_container_width=True):
        if not st.session_state.cards:
            st.warning("Vui lòng bốc bài trước khi giải!")
        else:
            with st.spinner("🔮 Đang phân tích sâu..."):
                result = llm_reader.interpret(
                    question or "Hãy phân tích tổng quát trải bài này cho tôi",
                    st.session_state.cards
                )
                st.session_state.interpretation = result

    if st.session_state.interpretation:
        display_results(st.session_state.interpretation)
    else:
        st.info("Nhấn **Giải Bài** sau khi bốc bài để nhận diễn giải.")