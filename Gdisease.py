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


n_class = 4



import torchvision.models as models

# 定义CBAM模块
class CBAMModule(nn.Module):
    def __init__(self, num_channels, reduction_ratio=16):
        super(CBAMModule, self).__init__()
        self.channel_attention = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Conv2d(num_channels, num_channels // reduction_ratio, kernel_size=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(num_channels // reduction_ratio, num_channels, kernel_size=1),
            nn.Sigmoid()
        )
        self.spatial_attention = nn.Sequential(
            nn.Conv2d(num_channels, 1, kernel_size=7, padding=3),
            nn.Sigmoid()
        )

    def forward(self, x):
        out = x * self.channel_attention(x)
        out = out * self.spatial_attention(out)
        return out


class SEModule(nn.Module):
    def __init__(self, channels, reduction=16):
        super(SEModule, self).__init__()
        self.avg_pool = nn.AdaptiveAvgPool2d(1)
        self.fc = nn.Sequential(
            nn.Linear(channels, channels // reduction),
            nn.ReLU(inplace=True),
            nn.Linear(channels // reduction, channels),
            #nn.Sigmoid()
            nn.Tanh()
        )

    def forward(self, x):
        b, c, _, _ = x.size()
        y = self.avg_pool(x).view(b, c)
        y = self.fc(y).view(b, c, 1, 1)
        return x * y

# 载入预训练的ResNet-18模型
model = models.resnet18(pretrained=True)
model.conv1 = nn.Sequential(
    nn.Conv2d(3, 64, kernel_size=3, stride=1, padding=1, bias=False),
    nn.BatchNorm2d(64),
    nn.ReLU(inplace=True),
    nn.Conv2d(64, 64, kernel_size=3, stride=1, padding=1, bias=False),
    nn.BatchNorm2d(64),
    nn.ReLU(inplace=True),
    nn.Conv2d(64, 64, kernel_size=3, stride=2, padding=1, bias=False)
)
num_features = model.fc.in_features
model.fc = nn.Sequential(
    nn.Linear(num_features, 512),  # 添加一个新的全连接层作为特征压缩
    nn.ReLU(),
    nn.AlphaDropout(0.2),  # 加入Alpha Dropout
    nn.Flatten(),  # 展平
    nn.Linear(512, n_class),  # 最终的分类层
    #nn.Softmax(dim=1)  # Softmax分类器
)
#model.fc = nn.Linear(model.fc.in_features, n_class)
# 找到res3a模块，并在其后添加SE模块
res3a = model.layer3[0]
res3a_se = nn.Sequential(
    res3a,
    SEModule(res3a.conv2.out_channels)
)
model.layer3[0] = res3a_se

# 找到res4a模块，并在其后添加CBAM模块
res4a = model.layer4[0]
res4a_CBAM = nn.Sequential(
    res4a,
    CBAMModule(res4a.conv2.out_channels)
)
model.layer4[0] = res4a_CBAM






def shibie(img):
    idx_to_label = {0: '黑腐病', 1: '黑痘病', 2: '叶枯病', 3: '健康'}
    img = test_transform(img)

    img = torch.reshape(img, (1, 3, 224, 224))
   # model_path = "D:/py/毕业设计/grapes_model.pth"
    model_path = "grapes_model.pth"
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

