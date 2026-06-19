import streamlit as st
from PIL import Image
import os

def apply_custom_css():
    st.markdown("""
    <style>
        .main {
            background-color: #0f0f1a;
        }
        .stApp {
            background-color: #0f0f1a;
            color: #e0e0ff;
        }
        h1, h2, h3 {
            color: #c9a0ff !important;
        }
        .card-container {
            background-color: #1a1a2e;
            border-radius: 12px;
            padding: 10px;
            text-align: center;
            border: 1px solid #4a3f8c;
            transition: all 0.3s;
        }
        .card-container:hover {
            border-color: #c9a0ff;
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(201, 160, 255, 0.2);
        }
        .badge {
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.9rem;
        }
        .reversed {
            background-color: #9f1239;
            color: white;
        }
        .upright {
            background-color: #166534;
            color: white;
        }
    </style>
    """, unsafe_allow_html=True)

def display_card(item, cards_dir, width=180):
    """Hiển thị một lá bài đẹp"""
    card = item["card"]
    is_reversed = item.get("reversed", False)
    
    path = os.path.join(cards_dir, card["img"])
    
    try:
        img = Image.open(path)
        if is_reversed:
            img = img.rotate(180)
        
        st.image(img, width=width)
        
        # Badge
        badge_color = "reversed" if is_reversed else "upright"
        badge_text = "🔄 Ngược" if is_reversed else "⬆️ Xuôi"
        
        st.markdown(f"""
            <div style="text-align: center; margin-top: 8px;">
                <span class="badge {badge_color}">{badge_text}</span>
            </div>
        """, unsafe_allow_html=True)
        
        st.caption(f"**{card['name_vi']}**")
        
    except Exception as e:
        st.error(f"Không tìm thấy hình: {card['img']}")