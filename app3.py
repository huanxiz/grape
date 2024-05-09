import streamlit as st
from PIL import Image
from datetime import datetime
from Gdisease import shibie
from 病害库 import disease_library ,disease_frequency
import time
import random
from all_leaves import all


from agricultural_activities import agricultural_activities_page
# 管理员账户信息
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin"
expert_USERNAME= "customer"
expert_PASSWORD="customer"
# 社区帖子文件路径
community_posts_file_path = "community_posts.txt"

def get_unanswered_questions():
    # 读取问题
    with open("questions.txt", "r", encoding="utf-8") as q_file:
        questions = q_file.readlines()

    # 读取答案
    answered_questions = set()
    try:
        with open("answers.txt", "r", encoding="utf-8") as a_file:
            for line in a_file:
                if line.startswith("Q: "):
                    # 假设每个问题都在以"Q: "开始的行中
                    question = line[len("Q: "):].strip()
                    answered_questions.add(question)
    except FileNotFoundError:
        # 如果答案文件不存在，意味着尚未有任何回答
        pass

    # 过滤出尚未被回答的问题
    unanswered = [q for q in questions if q.strip() not in answered_questions]

    return unanswered
def get_answered_questions():
    answered_questions = {}
    try:
        with open("answers.txt", "r", encoding="utf-8") as a_file:
            question, answer = None, None
            for line in a_file:
                if line.startswith("Q: "):
                    question = line[len("Q: "):].strip()
                elif line.startswith("A: "):
                    answer = line[len("A: "):].strip()
                if question and answer:
                    answered_questions[question] = answer
                    question, answer = None, None
    except FileNotFoundError:
        # 如果答案文件不存在，意味着尚未有任何回答
        pass
    return answered_questions


def kf_aq():
    st.subheader("客服反馈")

    if st.session_state.get("user_role", None) == "expert":  # 如果当前用户是专家
        st.subheader("客服反馈区")
        question_to_answer = st.selectbox("选择一个问题进行回答", get_unanswered_questions())
        expert_answer = st.text_area("输入你的回答", key="expert_answer")
        if st.button("提交回答"):
            # 确保专家选择了一个问题并输入了回答
            if question_to_answer and expert_answer:
                with open("answers.txt", "a", encoding="utf-8") as f:
                    f.write(f"Q: {question_to_answer}\nA: {expert_answer}\n\n")
                st.success("回答提交成功!")
                # 更新页面，显示最新未回答的问题列表
                st.experimental_rerun()
            else:
                st.error("请选择一个问题并输入回答。")

    elif st.session_state.get("user_role", None) == "user":  # 如果当前用户是普通用户
        st.subheader("用户提问区")
        user_question = st.text_input("输入你的问题", key="user_question")
        if st.button("提交问题"):
            if user_question:
                with open("questions.txt", "a", encoding="utf-8") as f:
                    f.write(f"{user_question}\n")
                st.success("问题提交成功!")

            else:
                st.error("请输入一个问题。")

    # 显示未回答和已回答的问题
    st.subheader("待回答问题")
    unanswered_questions = get_unanswered_questions()
    for question in unanswered_questions:
        st.text(question)


    st.subheader("已回答问题")
    answered_questions = get_answered_questions()
    if answered_questions:
        for question, answer in answered_questions.items():
            st.markdown(f"**Q: {question}**")
            st.markdown(f"> {answer}")
            st.markdown("---")  # 添加分隔线
    else:
        st.write("目前没有已回答的问题。")


def generate_unique_id():
    # 使用当前时间戳和随机数生成一个唯一的ID
    timestamp = int(time.time() * 1000)  # 毫秒级时间戳
    random_number = random.randint(1000, 9999)  # 生成一个随机数
    unique_id = f"{timestamp}{random_number}"
    return unique_id

# 读取社区帖子
def read_posts():
    posts = []
    try:
        with open(community_posts_file_path, "r", encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 5:
                    post_id, timestamp, username, content, likes = parts
                    posts.append({"id": post_id, "timestamp": timestamp, "username": username, "content": content, "likes": int(likes)})
                else:
                    print(f"行格式不正确：{line}")
    except FileNotFoundError:
        open(community_posts_file_path, "w", encoding='utf-8').close()
    return posts

def add_post(username, content):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_id = generate_unique_id()  # 您需要实现这个函数来生成唯一的ID
    post_line = f"{new_id}|{timestamp}|{username}|{content}|0\n"
    with open(community_posts_file_path, "a", encoding='utf-8') as file:
        file.write(post_line)
#点赞
def like_post(index):
    posts = read_posts()
    posts[index]["likes"] += 1  # 增加点赞数量
    with open(community_posts_file_path, "w", encoding='utf-8') as file:  # 重写文件以更新点赞数量
        for post in posts:
            post_line = f"{post['id']}|{post['timestamp']}|{post['username']}|{post['content']}|{post['likes']}\n"
            file.write(post_line)
# 显示社区交流页面
def show_community_page():
    st.subheader("社区交流板块")

    # 显示现有帖子
    posts = read_posts()
    for i, post in enumerate(reversed(posts)):  # 逆序显示最新的帖子
        st.text(f"{post['username']} - {post['timestamp']}")
        st.text_area("", value=post['content'], height=75, disabled=True)
        if st.button(f" 👍 {post['likes']}", key=f"like_{i}"):  # 点赞按钮，使用帖子的索引作为key
            like_post(len(posts) - 1 - i)  # 点击点赞按钮后，更新点赞数
            st.experimental_rerun()  # 重新加载页面以更新点赞数
    # 发布新帖子区域
    with st.form("new_post_form", clear_on_submit=True):
        new_post_content = st.text_area("分享你的经验或问题", help="写下你的经验或问题，并提交给社区。")
        submit_button = st.form_submit_button("发布")

        if submit_button and new_post_content:
            add_post(st.session_state["username"], new_post_content)
            st.success("✨ 帖子发布成功！")


def delete_post(post_id):
    print("Received post_id to delete:", post_id)
    posts = read_posts()
    for post in posts:
        print("Existing post_id:", post['id'])

    post_exists = any(post['id'] == post_id for post in posts)
    if post_exists:
            # 删除指定ID的帖子
            posts = [post for post in posts if post['id'] != post_id]
            # 重写文件以更新删除后的列表
            with open(community_posts_file_path, "w", encoding='utf-8') as file:
                for post in posts:
                    post_line = f"{post['id']}|{post['timestamp']}|{post['username']}|{post['content']}|{post['likes']}\n"
                    file.write(post_line)
            # 返回成功消息
            return True, "✔️ 帖子删除成功。"
    else:
            print("未找到指定ID的帖子。")
            return False, "❌ 帖子不存在。"
# 读取用户数据库
def read_users():
    users = {}
    with open("users.txt", "r", encoding='utf-8') as file:
        for line in file:
            username, password = line.strip().split(":")
            users[username] = password
    return users

# 删除用户
def delete_user(username):
    users = read_users()
    if username in users:
        del users[username]
        with open("users.txt", "w",encoding='utf-8') as file:
            for user, passw in users.items():
                file.write(f"{user}:{passw}\n")
        return True, "✔️用户删除成功"
    else:
        return False, "❌用户不存在"

# 注册新用户
def register(username, password):
    # 检查用户名和密码的长度
    if len(username) < 3:
        return False, "用户名至少需要3个字符"
    if len(password) < 4:
        return False, "密码至少需要4个字符"

    # 检查密码的复杂性
    if not any(char.isdigit() for char in password):
        return False, "密码需要至少包含一个数字"
    if not any(char.isalpha() for char in password):
        return False, "密码需要至少包含一个字母"

    # 读取现有的用户信息
    users = read_users()
    if username in users:
        return False, "用户名已存在"
    else:
        # 将新用户信息写入文件
        with open("users.txt", "a", encoding='utf-8') as file:
            file.write(f"{username}:{password}\n")
        return True, "✔️注册成功"

# 登录函数
def login(username, password):
    users = read_users()
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return True, "✔️登录成功", "admin"
    elif username == expert_USERNAME and password == expert_PASSWORD:
        return True, "✔️登录成功", "expert"
    elif username in users and users[username] == password:
        return True, "✔️登录成功", "user"
    elif username in users or (username == ADMIN_USERNAME and password != ADMIN_PASSWORD) or(username == expert_USERNAME and password != expert_PASSWORD) :
        return False, "❌密码错误", False
    else:
        return False, "❌用户不存在", False

# 初始化上传标志位
if "uploaded_flag" not in st.session_state:
    st.session_state["uploaded_flag"] = False

# 确定日志文件的位置
log_file_path = "upload_log.txt"

# 记录上传的图片名称和用户名
def log_uploaded_file(user_name, file_name, prediction_result,confidence):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"{timestamp}: 用户 - {user_name},{file_name},  {prediction_result}, {confidence}\n"
    with open(log_file_path, "a",encoding='utf-8') as log_file:
        log_file.write(log_line)
    st.session_state["uploaded_flag"] = True

def leaves():
    st.subheader("植物叶病害识别")
    uploaded_file = st.file_uploader("选择一张图片", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None and not st.session_state["uploaded_flag"]:
        image = Image.open(uploaded_file)
        st.image(image, caption="上传的图片", width=300)
        binghai, confidence = all(uploaded_file)
        st.write(f"预测的类别是: {binghai},{confidence}")

def show_upload_page():
    st.subheader("葡萄叶病害识别")
    uploaded_file = st.file_uploader("选择一张图片", type=["jpg", "jpeg", "png"])
    if uploaded_file is not None and not st.session_state["uploaded_flag"]:
        image = Image.open(uploaded_file)
        st.image(image, caption="上传的图片", width=300)
        binghai, confidence = shibie(image)
        st.write(f"预测的类别是: {binghai} ,{confidence}")
        log_uploaded_file(st.session_state["username"], uploaded_file.name, binghai,confidence)
        st.session_state["uploaded_flag"] = False
        #st.success(f"图片名称、用户名和预测结果已记录: {uploaded_file.name}, {st.session_state['username']}, {binghai}")
        if binghai == '黑腐病':
            st.write("黑腐病病状：\n叶片发病时，出现浅褐色圆形病斑，以后逐渐沿叶脉扩大为棕褐色不规则病斑，具狭窄的黑褐色边缘；病斑散生黑色小点，即病原菌的分生孢子器。")
            st.write("农业防止措施：\n加强葡萄园的卫生管理。在冬季修剪时，清除所有的病果、枝条，集中烧毁或深埋。同时，如果附近有遗弃的葡萄园，则应将之完全清除。")
        elif binghai == '黑痘病':
            st.write("黑痘病详细信息：\n发病叶片上出现针头大小的圆形褐色斑点，扩大后病斑直径为1～4mm，边缘暗褐色，中央灰白色，稍凹陷，干燥时病斑自中央破裂穿孔。如果叶脉和叶柄感病，则叶片扭曲、皱缩。")
            st.write("农业防止措施：\n秋季、葡萄落叶后清扫果园，将地面落叶、病穗扫净烧毁。冬季修剪时，仔细剪除病梢，摘除僵果，剖除主蔓上的粗皮，并收集烧毁。")
        elif binghai == '叶枯病':
            st.write("叶枯病详细信息：\n叶片受侵后，开始呈现半透明、边缘不清晰的油渍状小斑点，后发展为黄色至褐色多角形的斑点。天气潮湿时在病斑背面产生白色霜霉层，这就是病原菌的孢囊梗及孢子囊。")
            st.write("农业防止措施：\n对葡萄霜霉病的防治是建立在发病中心的出现日期、降水量、葡萄物候期的进程以及每种农药的残效期的基础之上的。内吸性农药可以防止雨水的淋洗，不仅有保护作用，还能阻止菌丝的生长。在生长季末期，最好喷施一次铜制剂。")



import pandas as pd

def show_records_page():
    st.subheader("上传记录查询")

    # 获取当前用户的角色和用户名
    user_role = st.session_state.get("user_role")
    current_username = st.session_state.get("username", "")

    # 对于管理员用户，提供一个搜索框
    if user_role == "admin":
        username_to_search = st.text_input("输入用户名以搜索特定用户记录，留空显示所有记录")
    else:
        # 非管理员用户无法搜索，只能查看自己的记录，因此不显示搜索框
        username_to_search = current_username
        st.write("您只能查看自己的记录。")

    try:
        with open(log_file_path, "r", encoding='utf-8') as log_file:
            records = log_file.readlines()
            filtered_records = []

            for record in records:
                # 解析每条记录中的用户名
                record_username = record.split("用户 - ", 1)[-1].split(",")[0].strip()

                # 如果是管理员且未输入搜索用户名，或者记录中的用户名与搜索或当前用户名匹配，则添加到过滤记录中
                if (user_role == "admin" and not username_to_search) or (record_username == username_to_search):
                    filtered_records.append(record)

            if not filtered_records:
                st.error("找不到相关的记录。")
                return

            # 处理记录，分离用户、图片和预测结果
            records_data = []
            for record in filtered_records:
                timestamp, details = record.strip().split(": ")
                user = details.split(",")[0].strip()
                image = details.split(",")[1].strip()
                prediction = details.split(",")[2].strip() if len(details.split(",")) > 2 else "N/A"
                records_data.append([timestamp, user, image, prediction])

            # 创建 DataFrame 并倒序排列
            df_records = pd.DataFrame(records_data, columns=["时间", "用户", "图片", "预测结果"]).iloc[::-1]

            # 重置索引，不在 DataFrame 中包含原始索引
            df_records = df_records.reset_index(drop=True)

            # 分页功能
            page_size = 7  # 每页显示的记录数
            total_pages = len(df_records) // page_size + (1 if len(df_records) % page_size > 0 else 0)

            # 分页逻辑调整，使得最新的记录显示在第一页
            page_number = st.number_input("选择页码", min_value=1, max_value=total_pages, value=1)
            start_index = (page_number - 1) * page_size
            end_index = start_index + page_size
            # 截取当前页的记录
            df_records_page = df_records.iloc[start_index:end_index]

            # 使用 st.table 显示表格，但不显示索引
            st.table(df_records_page)
    except FileNotFoundError:
        st.error("日志文件未找到。")

def main():
    st.title("🍇葡萄叶病害识别系统")

    if "username" not in st.session_state:
        st.session_state["username"] = None
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "登录"

    if st.session_state["username"] is None:
        if st.session_state["current_page"] == "登录":
            st.subheader("登录")
            username = st.text_input("用户名", key="login_username")
            password = st.text_input("密码", type="password", key="login_password")

            if st.button("登录"):
                success, message, user_role = login(username, password)
                if success:
                    st.session_state["username"] = username
                    st.session_state["user_role"] = user_role
                    st.session_state["current_page"] = "主页"
                else:
                    st.error(message)

            if st.button("前往注册"):
                st.session_state["current_page"] = "注册"

        elif st.session_state["current_page"] == "注册":
            st.subheader("注册新账号")
            new_username = st.text_input("选择一个用户名", key="register_username")
            new_password = st.text_input("设置一个密码", type="password", key="register_password")
            if st.button("创建账号"):
                success, message = register(new_username, new_password)
                if success:
                    st.success(message)
                    st.session_state["current_page"] = "登录"
                else:
                    st.error(message)

            if st.button("已有账号？登录"):
                st.session_state["current_page"] = "登录"

    else:
        st.success(f"****😃欢迎 {st.session_state['username']}!****")
        # if st.session_state.get("user_role", False) == "admin":
        #     page = st.sidebar.selectbox("选择功能", ["🌿上传图片", "🔍记录查询", "💬 社区交流","⚙️管理用户",'🗑️删除帖子'])
        #     if page == "⚙️管理用户":
        #         st.subheader("管理功能区")
        #         users = read_users()
        #         # 获取用户名列表
        #         user_names = list(users.keys())
        #         # 展示用户列表供管理员选择
        #         selected_user = st.selectbox("选择一个用户进行操作", user_names)
        #         # 如果管理员想要删除用户
        #         if st.button("删除用户"):
        #             success, message = delete_user(selected_user)
        #             if success:
        #                 st.success(message)
        #                 # 重新加载页面或者进行其他操作以更新用户列表
        #             else:
        #                 st.error(message)

        #     if page == "🗑️删除帖子":
        #         st.subheader("删除帖子")
        #         posts = read_posts()

        #         for post in posts:
        #             st.text(f"{post['username']} - {post['timestamp']}")
        #             st.text_area("", value=post['content'], height=75, disabled=True)

        #             if st.button(f"删除帖子", key=f"delete_{post['id']}"):
        #                 # 调用 delete_post 函数时传递帖子的唯一ID
        #                 success, message = delete_post(post['id'])
        #                 if success:
        #                     st.success(message)
        #                     st.experimental_rerun()  # 重新加载页面以更新帖子列表
        #                 else:
        #                     st.error(message)


        # elif st.session_state.get("user_role", False) == "expert":
        #     page = st.sidebar.selectbox("选择功能", ["🙍‍客服反馈","🌿上传图片", "🔍记录查询", "💬 社区交流", "📖病害库", "📊病害统计"])
        # else:
        #     page = st.sidebar.selectbox("选择功能", ["🌿上传图片", "🔍记录查询", "💬 社区交流","🙍‍客服反馈","📖病害库","📊病害统计","🚜 农作物事务记录","🍀植物叶病害识别"])

        # if st.session_state["current_page"] == "主页":
        #     if page == "🌿上传图片":
        #         show_upload_page()
        #     elif page == "🔍记录查询":
        #         show_records_page()
        #     elif page == "💬 社区交流":
        #         show_community_page()
        #     elif page == "📖病害库":
        #         disease_library()
        #     elif page == "📊病害统计":
        #          disease_frequency(log_file_path)
        #     elif page == "🙍‍客服反馈":
        #          kf_aq()
        #     elif page == "🚜 农作物事务记录":
        #          agricultural_activities_page()
        #     elif page == '🍀植物叶病害识别':
        #          leaves()
        #     if st.button("退出账号"):
        #         st.session_state["username"] = None
        #         st.session_state["current_page"] = "登录"
        #         st.session_state["uploaded_flag"] = False

if __name__ == "__main__":
    main()
