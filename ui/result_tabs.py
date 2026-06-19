import streamlit as st

def display_results(interpretation_text: str):
    """Hiển thị kết quả diễn giải theo tab đẹp mắt"""
    if not interpretation_text:
        return

    tab1, tab2 = st.tabs(["📜 Diễn Giải Chi Tiết", "💡 Tóm Tắt"])

    with tab1:
        st.markdown(interpretation_text)

    with tab2:
        st.markdown("### 🔑 Các điểm chính:")
        
        # Tách các phần chính từ kết quả
        lines = interpretation_text.split("\n")
        for line in lines:
            if line.strip().startswith("##") or line.strip().startswith("**"):
                st.markdown(f"**{line.strip('#* ')}**")
            elif line.strip() and not line.startswith("```"):
                if len(line) < 150:
                    st.write("• " + line.strip())
        
        st.info("💡 Nhấn vào tab **Diễn Giải Chi Tiết** để xem đầy đủ.")