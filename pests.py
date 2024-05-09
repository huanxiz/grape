import torch
from torchvision import transforms
from PIL import Image
from torchvision import models
import torch.nn as nn


n_class = 12

from efficientnet_pytorch import EfficientNet

import torch.optim as optim

# 载入预训练的EfficientNet-B4模型
model = EfficientNet.from_pretrained('efficientnet-b4')


model._fc = nn.Linear(model._fc.in_features, n_class)

# 加载模型权重（如果你有自己的权重文件，这一步仍然需要）
model.load_state_dict(torch.load("pest_model.pth", map_location='cpu'))

model.eval()  # 设置为评估模式

# 定义图片的转换操作
transform = transforms.Compose([
    transforms.Resize(256),  # 通常您需要调整到模型训练时使用的大小
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])


# 如果你有一个从类索引到实际类名的映射，你可以这样获取类名：
class_names = ['蚂蚁','蜜蜂','甲虫','毛毛虫','蚯蚓','蠼螋','蚱蜢','飞蛾','蛞蝓','蜗牛','黄蜂','象鼻虫']



def pest(img):
    image = Image.open(img).convert('RGB')
    image_tensor = transform(image)
    image_tensor = image_tensor.unsqueeze(0)  # 添加batch维度

    with torch.no_grad():
        outputs = model(image_tensor)
        # 计算每个类别的概率分布
        probabilities = torch.softmax(outputs, dim=1)
        # 获取最高概率的值和索引
        max_prob, predicted_idx = torch.max(probabilities, 1)
        predicted_class = predicted_idx.item()
        confidence = max_prob.item() * 100
    confidence_str = "{:.3f}%".format(confidence)
    label = class_names[predicted_class]
    return label, confidence_str

#label, confidence = pest('Dimnit (1).png')
#print(f"Predicted class name: {label}, Confidence: {confidence}")


