# -*- coding: utf-8 -*-

import os
import time
import random
import numpy as np
from PIL import Image, ImageChops, ImageEnhance


def save_image(img, savefilepath, save_prefix, i, action):
    """保存图片"""
    save_filename = f"{save_prefix}_{action}{i}.jpg"
    img.save(os.path.join(savefilepath, save_filename))


def image_brightness(img, savefilepath, save_prefix, i):
    """亮度调整"""
    bri = ImageEnhance.Brightness(img)
    for factor in [1.5]:
        bri_img = bri.enhance(factor)
        save_image(bri_img, savefilepath, save_prefix, i, f'brightness{factor}')
        i += 1
    return i

def image_noise(img, savefilepath, save_prefix, i):

    img_array = np.array(img)

    # 获取图像的行数、列数和通道数。
    rows, cols, ch = img_array.shape
    # 定义高斯噪声的平均值和方差。
    mean = 0
    var = 1.1
    # 计算标准差。
    sigma = var ** 0.5

    # 生成与图像大小相同的高斯噪声矩阵。
    gauss = np.random.normal(mean, sigma, (rows, cols, ch))
    gauss = gauss.reshape(rows, cols, ch)
    # 将高斯噪声添加到原始图像数组上。
    noisy_img = img_array + gauss
    # 将数值裁剪到0-255范围，并转换为无符号8位整型。
    noisy_img = np.clip(noisy_img, 0, 255).astype('uint8')
    # 将NumPy数组转换回PIL图像对象。
    noisy_img = Image.fromarray(noisy_img)
    # 保存带有高斯噪声的图像。
    save_image(noisy_img, savefilepath, save_prefix, i, 'noise')

    # 图像序号加1。
    i += 1
    return i


def image_salt_and_pepper_noise(img, savefilepath, save_prefix, i):

    img_array = np.array(img)
    rows, cols, ch = img_array.shape
    s_vs_p = 0.5
    amount = 0.04
    out = np.copy(img_array)
    # Pepper mode
    num_pepper = np.ceil(amount * rows * cols * ch * (1. - s_vs_p)).astype(int)
    coords = [np.random.randint(0, j - 1, num_pepper) for j in img_array.shape]
    out[coords[0], coords[1], coords[2]] = 0
    # Salt mode
    num_salt = np.ceil(amount * rows * cols * ch * s_vs_p).astype(int)
    coords = [np.random.randint(0, j - 1, num_salt) for j in img_array.shape]
    out[coords[0], coords[1], coords[2]] = 255
    noisy_img = Image.fromarray(out.astype('uint8'))
    save_image(noisy_img, savefilepath, save_prefix, i, 'salt_and_pepper_noise')
    i += 1
    return i


def image_expansion(filepath, savefilepath, save_prefix):
    i = 1
    all_files = [f for f in os.listdir(filepath) if os.path.isfile(os.path.join(filepath, f))]
    random.shuffle(all_files)
    files_to_process = all_files[:len(all_files) // 2]

    for filename in files_to_process:
        image_path = os.path.join(filepath, filename)
        print(f'正在处理图片：{image_path}')
        try:
            with Image.open(image_path) as img:
                if img.mode == "P":
                    img = img.convert('RGB')
                i = image_brightness(img, savefilepath, save_prefix, i)
            #    i = image_salt_and_pepper_noise(img, savefilepath, save_prefix, i)
            #    i = image_noise(img, savefilepath, save_prefix, i)

        except Exception as e:
            print(f'处理图片时发生错误：{e}')


if __name__ == '__main__':
    filepath = 'D:/py/毕业设计/grapes images/validation/4健康'
    savefilepath = 'D:/py/毕业设计/grapes/validation/4健康'
    save_prefix = 'image'

    start_time = time.time()
    image_expansion(filepath, savefilepath, save_prefix)
    end_time = time.time()
    print(f'总耗时：{end_time - start_time}秒')