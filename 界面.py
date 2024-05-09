import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from tkinter import ttk
def browse_image():
    filepath = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg;*.jpeg;*.png")])
    if filepath:
        image = Image.open(filepath)
        image = image.resize((300, 300))  # 调整图像尺寸
        photo = ImageTk.PhotoImage(image)
        image_label.configure(image=photo)
        image_label.image = photo
        result_label.configure(text="识别结果:")
        disease_name_label.configure(text="")
        confidence_label.configure(text="")
        status_bar.configure(text="请选择图像预处理选项或直接点击识别按钮")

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
    image_label.configure(image="")
    result_label.configure(text="")
    disease_name_label.configure(text="")
    confidence_label.configure(text="")
    result_listbox.delete(0, tk.END)
    status_bar.configure(text="图像和识别结果已清除")

# 创建主窗口
window = tk.Tk()
window.title("植物病害识别应用程序")
window_width = 600
window_height = 450
window.geometry(f"{window_width}x{window_height}")
# 设置背景图像
background_image = Image.open("D:/py/毕业设计/beijing.jpg")  # 替换为你的背景图像路径
background_photo = ImageTk.PhotoImage(background_image)
background_label = tk.Label(window, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

# 创建界面组件
style = ttk.Style()
style.configure("Transparent.TButton",
                padding=10,
                background="",
                foreground="white")
browse_button = ttk.Button(window, text="浏览", command=browse_image, style="Transparent.TButton")
recognize_button = ttk.Button(window, text="识别", command=recognize_image, style="Transparent.TButton")
clear_button = ttk.Button(window, text="清除", command=clear_image, style="Transparent.TButton")
image_label = tk.Label(window)
result_label = tk.Label(window, text="")
disease_name_label = tk.Label(window, text="")
confidence_label = tk.Label(window, text="")
result_listbox = tk.Listbox(window)
status_bar = tk.Label(window, text="请选择图像")

# 布局界面组件
browse_button.pack()
recognize_button.pack()
clear_button.pack()
image_label.pack()
result_label.pack()
disease_name_label.pack()
confidence_label.pack()
result_listbox.pack()
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# 运行主循环
window.mainloop()