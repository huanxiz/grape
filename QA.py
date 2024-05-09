import streamlit as st

import jieba

class ExpertSystem:
    def __init__(self):
        self.knowledge_base = {
            "黄叶病": {
                "description": "黄叶病是由于缺乏营养造成的。",
                "advice": "缺乏营养造成的,建议增加施肥。",
                "keywords": ["黄叶", "叶子变黄"]  # 知识库中的关键词
            },
            "白粉病": {
                "description": "白粉病是一种真菌病害，通常影响葡萄叶片、枝条和果实。",
                "advice": "真菌病害，通常影响葡萄叶片、枝条和果实,建议使用含硫的杀菌剂进行喷洒。",
                "keywords": ["白粉", "真菌", "叶片发白"]
            },
            "黑腐病": {
                "description": "黑腐病是葡萄最常见的病害之一，会导致果实腐烂。",
                "advice": "剪除受影响的果实和枝条，使用适当的杀菌剂。",
                "keywords": ["黑腐", "果实腐烂"]
            },
            "葡萄霜霉病": {
                "description": "霜霉病是一种严重影响葡萄园的真菌病害。",
                "advice": "真菌病害感染引起，保持葡萄园良好的通风，使用专门针对霜霉病的杀菌剂。",
                "keywords": ["霜霉", "叶片发霉"]
            },
            "葡萄黑痘病": {
                "description": "黑痘病病是一种严重影响葡萄园的真菌病害。",
                "advice": "秋季、葡萄落叶后清扫果园，将地面落叶、病穗扫净烧毁。冬季修剪时，仔细剪除病梢，摘除僵果，剖除主蔓上的粗皮，并收集烧毁.",
                "keywords": ["褐色斑点", "褐色","黑痘"]
            },
            "葡萄叶枯病": {
                "description": "叶枯病是一种严重影响葡萄园的真菌病害。",
                "advice": "使用吸性农药，可以防止雨水的淋洗，不仅有保护作用，还能阻止菌丝的生长。在生长季末期，最好喷施一次铜制剂。",
                "keywords": ["叶枯","叶子枯萎了"]
            },
            "修剪管理": {
                "description": "修剪是葡萄园管理中非常重要的一部分。",
                "advice": "规律进行修剪，以促进良好的通风和阳光照射。",
                "keywords": ["修剪", "葡萄枝条", "管理"]
            },
            "施肥要求": {
                "description": "葡萄对肥料的需求随生长阶段而变化。",
                "advice": "在生长初期施用氮肥，开花前后施用磷钾肥。",
                "keywords": ["施肥", "葡萄肥料", "氮肥", "磷钾肥"]
            },
            "灌溉技术": {
                "description": "葡萄的水分需求取决于气候和土壤类型。",
                "advice": "避免过度灌溉，特别是在生长后期，以防根系病害。",
                "keywords": ["灌溉", "浇水", "葡萄水分"]
            },
            "病虫害防治": {
                "description": "葡萄园常见的病虫害需要及时防治。",
                "advice": "定期检查葡萄园，及时使用生物防治或化学杀剂。",
                "keywords": ["病虫害", "防治", "葡萄害虫"]
            },
            "果实采收": {
                "description": "葡萄的采收时间对果实的品质有决定性影响。",
                "advice": "根据葡萄品种和市场需求确定最佳采收时间。",
                "keywords": ["采收", "葡萄收获", "成熟"]
            },
            # ...[其它病害]...
        }

    def ask(self, question):
        # 使用jieba进行中文分词
        question_keywords = jieba.lcut(question)
        for disease, info in self.knowledge_base.items():
            # 检查问题中是否包含知识库中定义的关键词
            if any(keyword in question for keyword in info["keywords"]):
                return f"建议方案是：{info['advice']}"
        return "抱歉，找不到关于这个问题的答案。请尝试提问其他病害。"

# 创建专家系统实例
expert_system = ExpertSystem()
# 创建专家系统实例
expert_system = ExpertSystem()

# 使用Streamlit创建一个简单的问答界面
def run_expert_system():
    st.title('病害问答系统')
    question = st.text_input('请输入你的问题：')
    if question:
        answer = expert_system.ask(question)
        st.markdown(f"**答案**: {answer}")

# if __name__ == "__main__":
#     run_expert_system()