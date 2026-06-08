import streamlit as st
import time
import os
from PIL import Image
from pathlib import Path

# 设置页面配置
st.set_page_config(
    page_title="月薪喵 - Streamlit版",
    page_icon="🐱",
    layout="centered"
)

# 注入 CSS 样式
st.markdown("""
    <style>
    .main {
        background-color: #1a1a1a;
        color: #ffffff;
    }
    .stApp {
        background: linear-gradient(180deg, #1a1a1a 0%, #2d2d2d 100%);
    }
    .cat-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 20px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-top: 20px;
    }
    .message {
        margin-top: 20px;
        font-size: 1.5em;
        color: #ffd700;
        text-align: center;
        font-weight: bold;
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
    }
    h1 {
        text-align: center;
        background: linear-gradient(45deg, #ff9a9e 0%, #fad0c4 99%, #fad0c4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3em !important;
        margin-bottom: 0.5em !important;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.title("月薪喵跳舞")
    
    # 容器
    with st.container():
        st.markdown('<div class="cat-container">', unsafe_allow_html=True)
        
        # 检查资源文件
        gif_path = Path("cat.gif")
        music_path = Path("music.mp3")
        
        if gif_path.exists():
            st.image(str(gif_path), use_container_width=True)
        else:
            st.error("未找到 cat.gif 文件，请确保文件在当前目录下。")
            
        st.markdown('<div class="message">--- 祝你前程似锦，未来可期！ ---</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

    # 音乐播放器
    if music_path.exists():
        st.write("🎵 背景音乐 (请点击播放)")
        st.audio(str(music_path), format="audio/mp3")
    else:
        st.warning("未找到 music.mp3 文件。")

    # 底部页脚
    st.markdown("""
        <div style="text-align: center; color: #666; margin-top: 50px; font-size: 0.8em;">
            © 2026 月薪喵 Streamlit 版 - 高考加油
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
