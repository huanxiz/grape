import streamlit as st
from PIL import Image
import torch
from torchvision import transforms
from torchvision import models


st.title ("🦜🔗课程设计")
label_style = """
    <style>
        .label {
            background-color: #4CAF50;
            color: white;
            padding: 10px;
            border-radius: 5px;
            font-weight: bold;
            text-align: center;
            box-shadow: 2px 2px 2px grey;
        }
    </style>
"""

# 设置页面标签
tab = st.sidebar.selectbox("选择标签", ["😄图像分类", "😆语音","😊文件扫描"])

if tab == "😄图像分类":
    st.subheader("图像分类")

if tab == "😆语音":
    st.subheader("语音分类")

    b_gen = st.button("人脸训练")
    if b_gen:
        st_info = st.empty()
        st_info.success("训练结束")

if tab == "😊文件扫描":
    st.subheader("文件扫描")

