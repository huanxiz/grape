import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from datetime import datetime
import matplotlib.font_manager as font_manager


# Path to your custom font
font_path = 'DroidSansFallback.ttf'

font_manager.fontManager.addfont(font_path)
plt.rcParams['font.family'] = 'Droid Sans Fallback'



def disease_library():
    st.subheader("病害库")
    diseases = [
        {
            'name': '黑腐病',
            'features': '叶片发病时，出现浅褐色圆形病斑，以后逐渐沿叶脉扩大为棕褐色不规则病斑，具狭窄的黑褐色边缘；病斑散生黑色小点，即病原菌的分生孢子器。',
            'treatment': '加强葡萄园的卫生管理。在冬季修剪时，清除所有的病果、枝条，集中烧毁或深埋。同时，如果附近有遗弃的葡萄园，则应将之完全清除。',
            'img_url': '黑腐病.JPG'
        },
        {
            'name': '黑痘病',
            'features': '发病叶片上出现针头大小的圆形褐色斑点，扩大后病斑直径为1～4mm，边缘暗褐色，中央灰白色，稍凹陷，干燥时病斑自中央破裂穿孔。如果叶脉和叶柄感病，则叶片扭曲、皱缩。',
            'treatment': '秋季、葡萄落叶后清扫果园，将地面落叶、病穗扫净烧毁。冬季修剪时，仔细剪除病梢，摘除僵果，剖除主蔓上的粗皮，并收集烧毁',
            'img_url': '黑痘病.JPG'
        },
        {
            'name': '叶枯病',
            'features': '病叶片受侵后，开始呈现半透明、边缘不清晰的油渍状小斑点，后发展为黄色至褐色多角形的斑点。天气潮湿时在病斑背面产生白色霜霉层，这就是病原菌的孢囊梗及孢子囊',
            'treatment': '对葡萄叶枯病的防治是建立在发病中心的出现日期、降水量、葡萄物候期的进程以及每种农药的残效期的基础之上的。内吸性农药可以防止雨水的淋洗，不仅有保护作用，还能阻止菌丝的生长。在生长季末期，最好喷施一次铜制剂。',
            'img_url': '叶枯病.JPG'
        }
    ]

    for index, disease in enumerate(diseases):
        # 初始化每个病害的展开状态
        if f"toggle_{index}" not in st.session_state:
            st.session_state[f"toggle_{index}"] = False

        # 按钮用来切换展开状态
        if st.button(disease['name']):
            st.session_state[f"toggle_{index}"] = not st.session_state[f"toggle_{index}"]

        # 根据展开状态来决定是否显示病害详情
        if st.session_state[f"toggle_{index}"]:
            st.image(disease['img_url'], caption=disease['name'])
            st.markdown(f"**病害特征：** {disease['features']}")
            st.markdown(f"**防治方法：** {disease['treatment']}")
            st.markdown("---")  # 分隔线


log_file_path = "upload_log.txt"


def disease_frequency(log_file_path):
    try:
        # 读取日志文件
        data = []
        with open(log_file_path, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split(", ")
                if len(parts) < 3:
                    continue

                # 解析时间戳和用户信息
                timestamp_str, user_info = parts[0].split(": 用户 - ")
                user_name, file_name = user_info.split(",")
                prediction_result = parts[1]
                confidence = parts[2]

                # 解析为日期对象
                timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
                # 保留年月日部分
                date = timestamp.date()
                # 保留年月部分
                month = timestamp.strftime("%Y-%m")
                data.append([date, month, user_name, file_name, prediction_result, float(confidence.rstrip('%'))])

        # 创建DataFrame
        df_logs = pd.DataFrame(data, columns=["date", "month", "user", "file_name", "prediction_result", "confidence"])



        # 当日病害统计
        current_date = datetime.now().date()
        #daily_frequency = df_logs_filtered[df_logs_filtered['date'] == current_date].groupby('prediction_result').size()

        daily_frequency = df_logs[df_logs['date'] == current_date].groupby('prediction_result').size()

        # 绘制当日病害频率图
        fig_daily, ax_daily = plt.subplots(figsize=(10, 6))
        daily_frequency.plot(kind='bar', ax=ax_daily, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        plt.title(f'{current_date} 病害发生频率')
        plt.xlabel('病害类型')
        plt.ylabel('发生次数')
        plt.xticks(rotation=45)
        st.pyplot(fig_daily)

        # 获取所有不重复的月份
        unique_months = df_logs['month'].unique()
        # 让用户选择一个月份
        selected_month = st.selectbox('请选择月份', unique_months)

        # # 月精度统计 - 仅针对选定的月份
        monthly_data_selected = df_logs[df_logs['month'] == selected_month]
        monthly_frequency_selected = monthly_data_selected.groupby(['prediction_result']).size()


        # 绘制选定月份的病害频率图
        fig_monthly_selected, ax_monthly_selected = plt.subplots(figsize=(10, 6))
        monthly_frequency_selected.plot(kind="bar", ax=ax_monthly_selected, color=['#1f77b4', '#ff7f0e', '#2ca02c'])
        plt.title(f'{selected_month} 病害发生频率')
        plt.xlabel('病害类型')
        plt.ylabel('发生次数')
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig_monthly_selected)

    except Exception as e:
        st.error(f"处理日志文件时发生错误: {e}")





