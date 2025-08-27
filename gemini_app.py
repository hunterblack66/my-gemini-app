import streamlit as st
import google.generativeai as genai
import os

# --- 页面标题和介绍 ---
st.set_page_config(page_title="我的专属 Gemini", page_icon="🤖")
st.title("🤖 我的专属 Gemini 应用")
st.write("这是一个在云端运行的 Gemini 应用。")

# --- 从Streamlit云端的 Secrets 中自动读取 API 密钥 ---
try:
    api_key = st.secrets["GOOGLE_API_KEY"]
except:
    st.error("错误：请在应用的 Secrets 中设置您的 Google API 密钥！")
    st.stop()

# --- 主聊天界面 ---
# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示历史消息
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 获取用户输入
if prompt := st.chat_input("您好，有什么可以帮您？"):
    # 将用户输入添加到聊天记录并显示
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 调用 Gemini API
    try:
        genai.configure(api_key=api_key)
        # *** 使用您指定的 gemini-2.5-pro 模型 ***
        model = genai.GenerativeModel('gemini-2.5-pro')

        with st.spinner("Gemini 正在思考..."):
            response = model.generate_content(prompt)

        assistant_response = response.text
        st.session_state.messages.append({"role": "assistant", "content": assistant_response})
        with st.chat_message("assistant"):
            st.markdown(assistant_response)

    except Exception as e:
        st.error(f"调用 API 时出错: {e}")