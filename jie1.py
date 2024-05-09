import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

def browse_image():
    filepath = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.jpeg;*.png")])
    if filepath:
        image = Image.open(filepath)
        image = image.resize((200, 200))  # 调整图像尺寸
        photo = ImageTk.PhotoImage(image)
        canvas.itemconfigure(image_label, image=photo)
        canvas.image = photo
#        disease_name_label.configure(text="")
#        confidence_label.configure(text="")
        status_bar.configure(text="请选择图像预处理选项或直接点击识别按钮")
        #canvas.coords(image_label, 250, 200)
def recognize_image():
    # 在这里添加图像识别的代码
    # 获取识别结果和可信度
    disease_results = [("Tomato Leaf Blight", "92%"), ("Tomato Mosaic Virus", "85%"), ("Healthy", "98%")]
    # 清空识别结果列表
    result_listbox.delete(0, tk.END)

    # 显示识别结果列表
    for disease, confidence in disease_results:
        result_listbox.insert(tk.END, f"{disease}: {confidence}")


    # 更新状态栏
    status_bar.configure(text="识别完成")

def clear_image():

    canvas.itemconfigure(image_label, image="")
    #disease_name_label.configure(text="")
    #confidence_label.configure(text="")
    result_listbox.delete(0, tk.END)
    status_bar.configure(text="图像和识别结果已清除")

# 创建主窗口
window = tk.Tk()
window.title("植物病害识别应用程序")
window_width = 600
window_height = 450
window.geometry(f"{window_width}x{window_height}")

# 创建画布
canvas = tk.Canvas(window, width=window_width, height=window_height)
canvas.pack()


# 背景图像
background_image = Image.open("D:/py/毕业设计/beijing.jpg")  # 替换为你的背景图像路径
background_photo = ImageTk.PhotoImage(background_image)
canvas.create_image(0, 0, anchor=tk.NW, image=background_photo)

# 创建界面组件
browse_button = canvas.create_rectangle(50, 100, 150, 150, outline="")
t = canvas.create_text(100, 125, text='上传', font=('楷体', 20, 'bold'), fill='blue')  # 按钮显示文本
canvas.tag_bind(browse_button, '<Button-1>', lambda event: bind_1(event))  # 关联鼠标点击事件
canvas.tag_bind(t, '<Button-1>', lambda event: bind_1(event))
canvas.tag_bind(browse_button, '<Motion>', lambda event: bind_2(event))  # 关联鼠标经过事件

recognize_button = canvas.create_rectangle(50, 200, 150, 250, outline="")
sb = canvas.create_text(100, 225, text='识别', font=('楷体', 20, 'bold'), fill='blue')  # 按钮显示文本
canvas.tag_bind(sb, '<Button-1>', lambda event: bind_3(event))
canvas.tag_bind(recognize_button, '<Button-1>', lambda event: bind_3(event))  # 关联鼠标点击事件
canvas.tag_bind(recognize_button, '<Motion>', lambda event: bind_4(event))  # 关联鼠标经过事件

clear_button = canvas.create_rectangle(100, 300, 150, 350,  outline="")
qc = canvas.create_text(100, 325, text='清除', font=('楷体', 20, 'bold'), fill='blue')  # 按钮显示文本
canvas.tag_bind(qc, '<Button-1>', lambda event: bind_5(event))  # 关联鼠标点击事件
canvas.tag_bind(clear_button, '<Button-1>', lambda event: bind_5(event))  # 关联鼠标点击事件
canvas.tag_bind(clear_button, '<Motion>', lambda event: bind_6(event))  # 关联鼠标经过事件

image_label = canvas.create_image(250, 200, anchor=tk.CENTER)

#result_label = tk.Label(window, text="", font=("Arial", 16))
#disease_name_label = tk.Label(window, text="", font=("Arial", 12))
#confidence_label = tk.Label(window, text="", font=("Arial", 12))
result_listbox = tk.Listbox(window)
result_listbox.place(x=430, y=100)
status_bar = tk.Label(window, text="请选择图像")

# 绑定按钮事件

# canvas.tag_bind(recognize_button, "<Button-1>", lambda e: recognize_image())
# canvas.tag_bind(clear_button, "<Button-1>", lambda e: clear_image())

def bind_1(event):  # 点击响应函数
    if 50 <= event.x <= 150 and 100 <= event.y <= 150:  # 响应的位置
        browse_image()

def bind_2(event):  # 鼠标经过响应函数
    if 50 <= event.x <= 150 and 100 <= event.y <= 150:  # 响应的位置
        #canvas.itemconfigure(browse_button, outline='white')  # 重设外框颜色
        canvas.itemconfigure(t, fill='white')  # 重设显示文本颜色
    else:
        #canvas.itemconfigure(browse_button, outline='blue')  # 恢复外框默认颜色
        canvas.itemconfigure(t, fill='blue')  # 恢复显示文本默认颜色

def bind_3(event):  # 点击响应函数
    if 50 <= event.x <= 150 and 200 <= event.y <= 250:  # 响应的位置
        recognize_image()

def bind_4(event):  # 鼠标经过响应函数
    if 50 <= event.x <= 150 and 200 <= event.y <= 250:  # 响应的位置
        #canvas.itemconfigure(recognize_button, outline='white')  # 重设外框颜色
        canvas.itemconfigure(sb, fill='white')  # 重设显示文本颜色
    else:
        #canvas.itemconfigure(recognize_button, outline='blue')  # 恢复外框默认颜色
        canvas.itemconfigure(sb, fill='blue')  # 恢复显示文本默认颜色

def bind_5(event):  # 点击响应函数
    if 50 <= event.x <= 150 and 300 <= event.y <= 350:  # 响应的位置
        clear_image()

def bind_6(event):  # 鼠标经过响应函数
    if 50 <= event.x <= 150 and 300 <= event.y <= 350:  # 响应的位置
        #canvas.itemconfigure(clear_button, outline='white')  # 重设外框颜色
        canvas.itemconfigure(qc, fill='white')  # 重设显示文本颜色
    else:
        #canvas.itemconfigure(clear_button, outline='blue')  # 恢复外框默认颜色
        canvas.itemconfigure(qc, fill='blue')  # 恢复显示文本默认颜色
# 布局界面组件
#result_label.pack()
#disease_name_label.pack()
#confidence_label.pack()
#result_listbox.pack()
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# 运行主循环
window.mainloop()