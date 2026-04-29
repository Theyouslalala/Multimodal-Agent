# 基于多模态情感计算的深度交互视听 Agent 群组

## 项目概述

该项目通过结合图像、语音和文本等多模态数据进行情感分析，旨在解决传统交互系统和数据分析中仅依赖文本数据的局限性，提升情感分析的准确率。该系统可以广泛应用于客服质检、心理健康辅导以及沉浸式陪伴等场景。

## 项目结构

- `image_emotion_analysis.py`：图像情感分析模块
- `audio_emotion_analysis.py`：音频情感分析模块
- `text_emotion_analysis.py`：文本情感分析模块
- `multi_modal_agent.py`：多模态融合与推理模块

## 环境依赖

```bash
pip install deepface librosa transformers torch scikit-learn opencv-python
```

## 使用方法

1. 在 `multi_modal_agent.py` 中，实例化 `MultiModalAgent` 类并提供输入数据路径。
2. 调用 `get_final_emotion()` 方法获取最终情感分析结果。

### 示例：

```python
from multi_modal_agent import MultiModalAgent

agent = MultiModalAgent('image.jpg', 'audio.wav', 'I am feeling great!')
final_emotion = agent.get_final_emotion()
print(f"The predicted emotion is: {final_emotion}")
```

## 贡献

欢迎贡献代码和提出问题，任何改进和优化都非常欢迎！
