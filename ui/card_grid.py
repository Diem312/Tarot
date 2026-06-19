import streamlit as st
from ui.components import display_card

def display_spread(cards, cards_dir):
    """Hiển thị toàn bộ trải bài theo grid"""
    if not cards:
        st.warning("Chưa có bài nào được bốc.")
        return

    num_cols = min(5, len(cards))
    cols = st.columns(num_cols)

    for i, item in enumerate(cards):
        with cols[i % num_cols]:
            display_card(item, cards_dir, width=170)