# -*- coding: utf-8 -*-

import os
import time
from PIL import Image, ImageChops, ImageEnhance

def save_image(img, savefilepath, save_prefix, i, action):
    """保存图片"""
    save_filename = "{}_{}{}.jpg".format(save_prefix, action, i)
    img.save(os.path.join(savefilepath, save_filename))

# def image_reversal(img, savefilepath, save_prefix, i):
#     """ 图像翻转，左右翻转和上下翻转 """
#     lr = img.transpose(Image.FLIP_LEFT_RIGHT)  # 左右翻转
#     ud = img.transpose(Image.FLIP_TOP_BOTTOM)  # 上下翻转
#     save_image(lr, savefilepath, save_prefix, i, 'lr')
#     save_image(ud, savefilepath, save_prefix, i + 1, 'ud')

def image_rotation(img, savefilepath, save_prefix, i):
    """图像旋转，旋转不同的角度 """
    #for angle in [20, 30, 40]:  # 可以扩展更多角度
    for angle in [90]:
        out = img.rotate(angle)
        save_image(out, savefilepath, save_prefix, i, 'rotate{}'.format(angle))
        i += 1
    return i

# def image_translation(img, savefilepath, save_prefix, i):
#     """图像平移"""
#     out_x = ImageChops.offset(img, 20, 0)  # 沿X轴平移
#     out_y = ImageChops.offset(img, 0, 20)  # 沿Y轴平移
#     save_image(out_x, savefilepath, save_prefix, i, 'transx')
#     save_image(out_y, savefilepath, save_prefix, i + 1, 'transy')

def image_brightness(img, savefilepath, save_prefix, i):
    """亮度调整"""
    bri = ImageEnhance.Brightness(img)
    #for factor in [0.8, 1.2]:  # 可以扩展更多亮度调整
    for factor in [1.2]:
        bri_img = bri.enhance(factor)
        save_image(bri_img, savefilepath, save_prefix, i, 'brightness{}'.format(factor))
        #i += 1
    return i

# 后续的函数与 image_brightness 类似，新增一个返回 i 的逻辑

def image_expansion(filepath, savefilepath, save_prefix):
    i = 1
    for filename in os.listdir(filepath):  # 直接遍历目标文件夹
        image_path = os.path.join(filepath, filename)  # 使用 os.path.join 拼接路径
        print('正在处理图片：', image_path)
        try:
            with Image.open(image_path) as img:
                if img.mode == "P":
                    img = img.convert('RGB')
                # 调用图像处理函数，并更新 i 索引
                # image_reversal(img, savefilepath, save_prefix, i)
                # i += 2  # 更新 i，因为 image_reversal 保存了两幅图
                i = image_rotation(img, savefilepath, save_prefix, i)
                # image_translation(img, savefilepath, save_prefix, i)
                #i += 2
                i = image_brightness(img, savefilepath, save_prefix, i)
                # 其他图像处理函数...
        except Exception as e:
            print('处理图片时发生错误：', e)

if __name__ == '__main__':
    # 设置图片路径和保存路径
    filepath = 'D:/py/毕业设计/grapes images/validation/1黑腐病'
    savefilepath = 'D:/py/毕业设计/grapes/val/黑腐病'
    save_prefix = 'image'

    start_time = time.time()
    image_expansion(filepath, savefilepath, save_prefix)
    end_time = time.time()
    print('总耗时：{}秒'.format(end_time - start_time))