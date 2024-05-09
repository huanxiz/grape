from torchvision import transforms
from PIL import Image
from torchvision import models
import torch.nn as nn

from torchvision.models.resnet import ResNet18_Weights



import torch
import torch.nn as nn
import torchvision.models as models
n_class = 38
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
model = models.resnet18(weights=ResNet18_Weights.DEFAULT)

num_features = model.fc.in_features
model.fc = nn.Sequential(
    nn.Linear(num_features, 512),  # 添加一个新的全连接层作为特征压缩
    nn.ReLU(),
    nn.AlphaDropout(0.2),  # 加入Alpha Dropout
    nn.Flatten(),  # 展平
    nn.Linear(512, n_class),  # 最终的分类层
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




# 加载模型权重（如果你有自己的权重文件，这一步仍然需要）
model.load_state_dict(torch.load("best_model (1).pth", map_location='cpu'))

model.eval()  # 设置为评估模式

# 定义图片的转换操作
transform = transforms.Compose([
    transforms.Resize(256),  # 通常您需要调整到模型训练时使用的大小
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])


class_names=['Apple___Apple_scab','Apple___Black_rot','Apple___Cedar_apple_rust','Apple___healthy','Blueberry___healthy',
'Cherry_(including_sour)___Powdery_mildew','Cherry_(including_sour)___healthy','Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
'Corn_(maize)___Common_rust_','Corn_(maize)___Northern_Leaf_Blight','Corn_(maize)___healthy','Grape___Black_rot','Grape___Esca_(Black_Measles)',
 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)','Grape___healthy','Orange___Haunglongbing_(Citrus_greening)','Peach___Bacterial_spot',
 'Peach___healthy','Pepper,_bell___Bacterial_spot','Pepper,_bell___healthy','Potato___Early_blight',
'Potato___Late_blight','Potato___healthy','Raspberry___healthy','Soybean___healthy','Squash___Powdery_mildew','Strawberry___Leaf_scorch','Strawberry___healthy',
'Tomato___Bacterial_spot','Tomato___Early_blight','Tomato___Late_blight','Tomato___Leaf_Mold',
'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite','Tomato___Target_Spot','Tomato___Tomato_Yellow_Leaf_Curl_Virus','Tomato___Tomato_mosaic_virus',
'Tomato___healthy']

def all(img):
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
        confidence = max_prob.item()*100
    confidence_str = "{:.3f}%".format(confidence)
    label = class_names[predicted_class]
    return label, confidence_str


# label, confidence = all('Grape fruit/kyoho/kyoho (2).jpg')
# print(f"Predicted class name: {label}, Confidence: {confidence}")


