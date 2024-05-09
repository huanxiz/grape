import tkinter as tk

# 假设details_window已经被创建为顶级窗口
details_window = tk.Tk()
details_window.title("详细信息")
details_window.geometry("600x400")

# 创建第一个Label，加上边框，调整背景和文本颜色
info_label = tk.Label(details_window, text="", font=("Arial", 12), justify="left", wraplength=500,
                      borderwidth=2, relief="solid", bg="lightblue", fg="black")
info_label.pack(padx=10, pady=10, fill="both", expand=True)

# 创建第二个Label，同样加上边框，调整背景和文本颜色
fz_lable = tk.Label(details_window, text="", font=("Arial", 12), justify="left", wraplength=500,
                    borderwidth=2, relief="solid", bg="lightyellow", fg="black")
fz_lable.pack(padx=10, pady=10, fill="both", expand=True)

# 根据binghai变量的值展示不同的信息
binghai = '黑腐病'  # 示例变量，实际使用时可能来源于其他部分的代码
if binghai == '黑腐病':
    info_label.config(text="黑腐病病状：\n叶片发病时，出现浅褐色圆形病斑，以后逐渐沿叶脉扩大为棕褐色不规则病斑，具狭窄的黑褐色边缘；病斑散生黑色小点，即病原菌的分生孢子器。")
    fz_lable.config(text="农业防止措施：\n加强葡萄园的卫生管理。在冬季修剪时，清除所有的病果、枝条，集中烧毁或深埋。同时，如果附近有遗弃的葡萄园，则应将之完全清除。")

details_window.mainloop()
