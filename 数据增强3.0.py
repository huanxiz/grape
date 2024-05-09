import os
import time
import random
import numpy as np
from PIL import Image, ImageChops, ImageEnhance
import cv2


def save_image(img, savefilepath, save_prefix, i, action):
    """保存图片"""
    save_filename = f"{save_prefix}_{action}{i}.jpg"
    img.save(os.path.join(savefilepath, save_filename))


def image_brightness(img, savefilepath, save_prefix, i):
    """亮度调整"""
    bri = ImageEnhance.Brightness(img)
    for factor in [3.3]:
        bri_img = bri.enhance(factor)
        save_image(bri_img, savefilepath, save_prefix, i, f'brightness{factor}')
        i += 1
    return i


def image_noise(img, savefilepath, save_prefix, i):
    img_array = np.array(img)
    rows, cols, ch = img_array.shape
    mean = 0
    var = 1.1
    sigma = var ** 0.5
    gauss = np.random.normal(mean, sigma, (rows, cols, ch))
    gauss = gauss.reshape(rows, cols, ch)
    noisy_img = img_array + gauss
    noisy_img = np.clip(noisy_img, 0, 255).astype('uint8')
    noisy_img = Image.fromarray(noisy_img)
    save_image(noisy_img, savefilepath, save_prefix, i, 'noise')
    i += 1
    return i


def image_salt_and_pepper_noise(img, savefilepath, save_prefix, i):
    img_array = np.array(img)
    rows, cols, ch = img_array.shape
    s_vs_p = 0.5
    amount = 0.04
    out = np.copy(img_array)
    num_pepper = np.ceil(amount * rows * cols * ch * (1. - s_vs_p)).astype(int)
    coords = [np.random.randint(0, j - 1, num_pepper) for j in img_array.shape]
    out[coords[0], coords[1], coords[2]] = 0
    num_salt = np.ceil(amount * rows * cols * ch * s_vs_p).astype(int)
    coords = [np.random.randint(0, j - 1, num_salt) for j in img_array.shape]
    out[coords[0], coords[1], coords[2]] = 255
    noisy_img = Image.fromarray(out.astype('uint8'))
    save_image(noisy_img, savefilepath, save_prefix, i, 'salt_and_pepper_noise')
    i += 1
    return i


def GridMask(img, savefilepath, save_prefix, i):
    img_array = np.array(img)
    img_h, img_w, _ = img_array.shape
    # x = 15
    # y = 15
    # w = 25
    # h = 25
    # l = 39

    x = 0
    y = 0
    w = 0
    h = 0
    l = 255

    temp = x
    while y < img_h:
        x = temp
        while x < img_w:
            if x + l >= img_w or y + l > img_h:
                break
            for m in range(x, x + l):
                for n in range(y, y + l):
                    img_array[n, m, :] = 0
            x = x + l + w
        y = y + l + h

    gridmask_img = Image.fromarray(img_array)
    save_image(gridmask_img, savefilepath, save_prefix, i, 'gridmask')
    i += 1
    return i


def image_expansion(filepath, savefilepath, save_prefix):
    i = 1
    for filename in os.listdir(filepath):
        image_path = os.path.join(filepath, filename)
        print(f'正在处理图片：{image_path}')
        try:
            with Image.open(image_path) as img:
                if img.mode == "P":
                    img = img.convert('RGB')
                i = image_brightness(img, savefilepath, save_prefix, i)
                #i = image_salt_and_pepper_noise(img, savefilepath, save_prefix, i)
                #i = image_noise(img, savefilepath, save_prefix, i)
                i = GridMask(img, savefilepath, save_prefix, i)

        except Exception as e:
            print(f'处理图片时发生错误：{e}')

if __name__ == '__main__':
    filepath = 'D:/py/毕业设计/葡萄叶霜霉病'
    savefilepath = 'D:/py/毕业设计/葡萄叶'
    save_prefix = 'image'

    start_time = time.time()
    image_expansion(filepath, savefilepath, save_prefix)
    end_time = time.time()
    print(f'总耗时：{end_time - start_time}秒')