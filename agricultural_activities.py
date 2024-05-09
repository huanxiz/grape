import csv
import os
import streamlit as st
def log_agricultural_activity(username, area, operation_datetime_str, operation_type, details):
    folder_name = "activity_logs"  # 定义文件夹名称
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)  # 如果文件夹不存在，则创建文件夹
    filename = os.path.join(folder_name, f"{username}_activities.csv")  # 定义完整的文件路径
    file_exists = os.path.isfile(filename)
    with open(filename, 'a', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['区域', '作业时间', '作业类型', '详细记录']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            '区域': area,
            '作业时间': operation_datetime_str,
            '作业类型': operation_type,
            '详细记录': details
        })
import pandas as pd

def show_user_activities(username):

    folder_name = "activity_logs"
    filename = os.path.join(folder_name, f"{username}_activities.csv")
        # 接下来的代码确保文件存在并读取数据……
    if not os.path.isfile(filename):
        st.error("您还没有任何记录。")
        return

    df = pd.read_csv(filename)
    st.write(df)


from datetime import datetime


def agricultural_activities_page():
    st.subheader("农作物事务记录")
    with st.form("activity_log_form", clear_on_submit=True):
        area = st.text_input("输入农作物区域", key="activity_area")
        # 使用日期选择器和时间选择器来输入作业时间
        operation_date = st.date_input("选择作业日期", key="activity_date")
        operation_time = st.time_input("选择作业具体时间", key="activity_time")
        operation_type = st.selectbox("选择作业类型", ["打药", "施肥", "灌溉", "采摘"], key="activity_type")
        details = st.text_area("输入详细记录", key="activity_details")
        submit_button = st.form_submit_button("记录活动")

        if submit_button:
            # 合并日期和时间成为一个完整的时间戳
            operation_datetime = datetime.combine(operation_date, operation_time)
            # 将datetime对象格式化为字符串
            operation_datetime_str = operation_datetime.strftime("%Y-%m-%d %H:%M:%S")

            # 调用函数记录活动，传递格式化的时间字符串
            log_agricultural_activity(st.session_state["username"], area, operation_datetime_str, operation_type,
                                      details)
            st.success("活动记录成功！")

    # 显示用户的农业活动记录
    show_user_activities(st.session_state["username"])