import torch
import torch.nn as nn
from PIL import Image
import numpy as np
import pandas as pd
from tqdm import tqdm

import torch
import torchvision
import torch.nn as nn
import torch.nn.functional as F

import matplotlib.pyplot as plt
from torchvision import transforms


from torchvision import datasets

# 训练集图像预处理：缩放裁剪、图像增强、转 Tensor、归一化
train_transform = transforms.Compose([transforms.RandomResizedCrop(224),
                                      transforms.RandomHorizontalFlip(),
                                      transforms.ToTensor(),
                                      transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
                                     ])

# 测试集图像预处理-RCTN：缩放、裁剪、转 Tensor、归一化
test_transform = transforms.Compose([transforms.Resize(256),
                                     transforms.CenterCrop(224),
                                     transforms.ToTensor(),
                                     transforms.Normalize(
                                         mean=[0.485, 0.456, 0.406],
                                         std=[0.229, 0.224, 0.225])
                                    ])

train_path="D:/py/毕业设计/grapes images/train"
test_path="D:/py/毕业设计/grapes images/validation"
# 载入训练集
train_dataset = datasets.ImageFolder(train_path, train_transform)

# 载入测试集
test_dataset = datasets.ImageFolder(test_path, test_transform)

test_data_size=len(test_dataset)

# 各类别名称
class_names = train_dataset.classes
n_class = len(class_names)
# 映射关系：类别 到 索引号
train_dataset.class_to_idx
# 映射关系：索引号 到 类别
idx_to_labels = {y:x for x,y in train_dataset.class_to_idx.items()}
#print(idx_to_labels)

#image_path = "D:/py/毕业设计/grapes images/validation/Grape___Black_rot/0aff8add-93ad-4099-97ae-23515744e620___FAM_B.Rot 0748_flipLR.JPG"
#image = Image.open(image_path)

# image = test_transform(image)
# print(image.shape)
# image = torch.reshape(image, (1, 3, 224, 224))




class BaselineCNNModel(nn.Module):
    def __init__(self):
        super(BaselineCNNModel, self).__init__()

        self.conv1 = nn.Conv2d(3, 32, kernel_size=6, padding=2)
        self.bn1 = nn.BatchNorm2d(32)
        self.pool1 = nn.MaxPool2d(kernel_size=2)

        self.conv2 = nn.Conv2d(32, 32, kernel_size=5, padding=2)
        self.bn2 = nn.BatchNorm2d(32)
        self.pool2 = nn.MaxPool2d(kernel_size=2)

        self.conv3 = nn.Conv2d(32, 32, kernel_size=4, padding=2)
        self.bn3 = nn.BatchNorm2d(32)
        self.pool3 = nn.MaxPool2d(kernel_size=2)

        self.conv4 = nn.Conv2d(32, 32, kernel_size=3, padding=1)
        self.bn4 = nn.BatchNorm2d(32)
        self.pool4 = nn.MaxPool2d(kernel_size=2)

        self.conv5 = nn.Conv2d(32, 32, kernel_size=3, padding=1)
        self.bn5 = nn.BatchNorm2d(32)
        self.pool5 = nn.MaxPool2d(kernel_size=2)

        self.conv6 = nn.Conv2d(32, 32, kernel_size=3, padding=1)
        self.bn6 = nn.BatchNorm2d(32)

        self.conv7 = nn.Conv2d(32, 32, kernel_size=3, padding=1)
        self.bn7 = nn.BatchNorm2d(32)
        self.pool7 = nn.MaxPool2d(kernel_size=2)

        self.dropout = nn.Dropout(p=0.2)
        self.flatten = nn.Flatten()
        self.fc1 = nn.Linear(288, 256)
        self.fc2 = nn.Linear(256, 256)
        self.fc3 = nn.Linear(256, 4)

    def forward(self, x):
        x = self.pool1(nn.ReLU()(self.bn1(self.conv1(x))))
        x = self.pool2(nn.ReLU()(self.bn2(self.conv2(x))))
        x = self.pool3(nn.ReLU()(self.bn3(self.conv3(x))))
        x = self.pool4(nn.ReLU()(self.bn4(self.conv4(x))))
        x = self.pool5(nn.ReLU()(self.bn5(self.conv5(x))))
        x = nn.ReLU()(self.bn6(self.conv6(x)))
        x = self.pool7(nn.ReLU()(self.bn7(self.conv7(x))))
        x = self.dropout(x)
        x = self.flatten(x)
        x = nn.ReLU()(self.fc1(x))
        x = nn.ReLU()(self.fc2(x))
        x = self.fc3(x)
        return x





# model = BaselineCNNModel()
# model_path = "D:/py/毕业设计/putao_model.pth"
# model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
# model.eval()
# with torch.no_grad():
#     output = model(image)
# print(output)
#
# print(output.argmax(1))
# predicted_label = output.argmax(1).item()
# print(idx_to_labels[predicted_label])

def shibie(img):
    idx_to_label = {0: '黑腐病', 1: '黑痘病', 2: '叶枯病', 3: '健康'}
    img = test_transform(img)

    img = torch.reshape(img, (1, 3, 224, 224))
    model = BaselineCNNModel()
    model_path = "D:/py/毕业设计/putao_model.pth"
    model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
    model.eval()
    with torch.no_grad():
        output = model(img)
        probabilities = F.softmax(output, dim=1)
    predicted_label = output.argmax(1).item()
    #print(idx_to_labels[predicted_label])

    confidence = probabilities[0][predicted_label].item()* 100
    confidence_str = "{:.3f}%".format(confidence)
    return idx_to_label[predicted_label],confidence_str
#shibie(image)