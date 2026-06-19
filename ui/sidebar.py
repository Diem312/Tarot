import streamlit as st

def display_sidebar():
    with st.sidebar:
        st.title("🔮 Tarot Tâm Linh")
        
        st.markdown("---")
        
        st.subheader("📌 Hướng dẫn")
        st.markdown("""
        - Nhập câu hỏi rõ ràng
        - Chọn kiểu trải bài
        - Bốc bài mới
        - Nhấn **Giải Bài Bằng AI**
        """)
        
        st.markdown("---")
        
        st.caption("Phiên bản: 1.0")
        st.caption("Được hỗ trợ bởi Groq + Llama 3.3")
        
        if st.button("🗑️ Xóa lịch sử", type="secondary"):
            if "interpretation" in st.session_state:
                st.session_state.interpretation = None
            st.rerun()