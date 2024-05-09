import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from 测试 import shibie
def browse_image():
    global photo
    global image
    filepath = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.jpeg;*.png")])
    if filepath:
        image = Image.open(filepath)
        images = image.resize((256, 256))  # 调整图像尺寸
        photo = ImageTk.PhotoImage(images)
        canvas.itemconfigure(image_label, image=photo)
        canvas.image = photo
#        disease_name_label.configure(text="")
#        confidence_label.configure(text="")
        status_bar.configure(text="请点击识别按钮")
        #canvas.coords(image_label, 250, 200)

def details():
    global binghai
    details_window = tk.Toplevel(window)
    details_window_width = 600
    details_window_height = 450
    details_window.geometry(f"{details_window_width}x{details_window_height}")
    details_window.title("病害详情")


    # 创建一个Label来显示病害的详细信息
    info_label = tk.Label(details_window, text="", font=("Arial", 12), justify="left", wraplength=500,
                          borderwidth=2, relief="solid", bg="lightblue", fg="black")
    info_label.pack(padx=10, pady=10, fill="both", expand=True)

    # 创建第二个Label，同样加上边框，调整背景和文本颜色
    fz_lable = tk.Label(details_window, text="", font=("Arial", 12), justify="left", wraplength=500,
                        borderwidth=2, relief="solid", bg="lightyellow", fg="black")
    fz_lable.pack(padx=10, pady=10, fill="both", expand=True)

    # 根据binghai变量的值展示不同的信息
    if binghai == '黑腐病':
        info_label.config(text="黑腐病病状：\n叶片发病时，出现浅褐色圆形病斑，以后逐渐沿叶脉扩大为棕褐色不规则病斑，具狭窄的黑褐色边缘；病斑散生黑色小点，即病原菌的分生孢子器。")
        fz_lable.config(text="农业防止措施：\n加强葡萄园的卫生管理。在冬季修剪时，清除所有的病果、枝条，集中烧毁或深埋。同时，如果附近有遗弃的葡萄园，则应将之完全清除")
    elif binghai == '黑痘病':
        info_label.config(text="黑痘病详细信息：\n发病叶片上出现针头大小的圆形褐色斑点，扩大后病斑直径为1～4mm，边缘暗褐色，中央灰白色，稍凹陷，干燥时病斑自中央破裂穿孔。如果叶脉和叶柄感病，则叶片扭曲、皱缩。")
        fz_lable.config(text="农业防止措施：\n秋季、葡萄落叶后清扫果园，将地面落叶、病穗扫净烧毁。冬季修剪时，仔细剪除病梢，摘除僵果，剖除主蔓上的粗皮，并收集烧毁")

    elif binghai == '叶枯病':
        info_label.config(text="叶枯病详细信息：\n叶片受侵后，开始呈现半透明、边缘不清晰的油渍状小斑点，后发展为黄色至褐色多角形的斑点。天气潮湿时在病斑背面产生白色霜霉层，这就是病原菌的孢囊梗及孢子囊")
        fz_lable.config(text="农业防止措施：\n对葡萄霜霉病的防治是建立在发病中心的出现日期、降水量、葡萄物候期的进程以及每种农药的残效期的基础之上的。内吸性农药可以防止雨水的淋洗，不仅有保护作用，还能阻止菌丝的生长。在生长季末期，最好喷施一次铜制剂。")
    else:
        info_label.config(text="未知的病害类型。")
def recognize_image():
    global photo,image,binghai

    if 'photo' in globals() and 'image' in globals() and photo is not None and image is not None:
        # 创建新的顶级窗口来显示识别结果
        result_window = tk.Toplevel(window)
        result_window_width = 600
        result_window_height = 450
        result_window.geometry(f"{result_window_width}x{result_window_height}")
        result_window.title("识别结果")

        # 显示上传的图片
        uploaded_image_label = tk.Label(result_window, image=photo)
        uploaded_image_label.pack()

        binghai,confidence=shibie(image)

        bh = tk.Label(result_window, text=binghai, font=("Arial", 16))
        bh.pack()
        conf=tk.Label(result_window, text=confidence, font=("Arial", 16))
        conf.pack()

        if binghai != "健康":
            green_button = tk.Button(result_window, text="病害详情", fg="white", bg="green", relief="ridge", command=details)
            green_button.configure(width=15, height=2)
            green_button.pack()


        # 更新状态栏提示
        status_bar.configure(text="图像识别完成")
    else:
        status_bar.configure(text="未上传图片")

def clear_image():
    global photo,image
    canvas.itemconfigure(image_label, image="")
    status_bar.configure(text="图像已清除")
    photo = None
    image = None

# 创建主窗口
window = tk.Tk()
window.title("植物病害识别应用程序")
window_width = 600
window_height = 450
# window_width = 2000
# window_height = 1500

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

image_label = canvas.create_image(350,200, anchor=tk.CENTER)

#result_label = tk.Label(window, text="", font=("Arial", 16))
#disease_name_label = tk.Label(window, text="", font=("Arial", 12))
#confidence_label = tk.Label(window, text="", font=("Arial", 12))
#result_listbox = tk.Listbox(window)
#result_listbox.place(x=430, y=100)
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
status_bar.place(relx=0.5, rely=1.0, anchor=tk.S)
# 运行主循环
window.mainloop()