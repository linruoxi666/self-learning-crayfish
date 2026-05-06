# 🦞 小龙虾自我学习、反思skill

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Stars](https://img.shields.io/github/stars/linruoxi666/self-learning-crayfish?style=social)

*一个具备自我学习和自我反思能力的 AI 助手技能*

</div>

---

## ✨ 功能特性

| 特性 | 说明 |
|------|------|
| 🌐 **联网主动学习** | 用户说「去学习 XXX」时，自动联网搜索并学习相关知识 |
| 🧠 **自我学习** | 通过用户反馈学习新的问答对 |
| 🔍 **自我反思** | 自动分析回答质量，生成改进建议 |
| 💾 **知识库持久化** | 将学习内容保存到 JSON 文件 |
| 🔗 **相似查询匹配** | 基于关键词匹配相似问题 |
| 📊 **性能追踪** | 记录回答数、有帮助回答数、联网学习次数等 |

---

## 📁 文件说明

```
小龙虾技能/
├── 🐍 crayfish_skill.py      # 核心技能实现（包含联网学习）
├── 📖 example_usage.py       # 使用示例
├── 📝 README.md               # 说明文档
└── 🚫 .gitignore             # Git忽略文件
```

---

## 🚀 快速开始

### 安装依赖

```bash
pip install requests
```

### 运行交互式模式

```bash
cd "E:\小龙虾技能"
python crayfish_skill.py
```

### 代码调用

```python
from crayfish_skill import CrayfishSkill

# 创建助手实例
crayfish = CrayfishSkill()

# 🌐 让小龙虾联网学习！
crayfish.learn_from_web("Python 编程语言")

# 提问
response = crayfish.process_query("什么是 Python")
print(response)

# 查看学习总结
summary = crayfish.get_learning_summary()
print(summary)
```

---

## 💬 交互命令

| 命令 | 说明 |
|------|------|
| `去学习 XXX` / `学习 XXX` | 让小龙虾联网学习某个主题 |
| `帮我查 XXX` / `什么是 XXX` | 搜索并学习相关知识 |
| `feedback` | 提供反馈让小龙虾学习 |
| `summary` | 查看学习总结 |
| `quit` | 退出程序 |

---

## 🔧 核心方法

| 方法 | 说明 |
|------|------|
| `learn_from_web(topic)` | 🌐 **联网主动学习**，搜索并学习主题相关内容 |
| `process_query(query)` | 处理用户问题 |
| `self_learn(query, response, feedback)` | 学习新的问答对 |
| `self_reflect(query, response)` | 反思回答质量 |
| `improve_response(response, reflection)` | 改进回答 |
| `get_learning_summary()` | 获取学习总结 |
| `provide_feedback(feedback)` | 提供反馈 |

---

## 🔄 联网学习流程

```
用户说「去学习 Python」
        ↓
┌─────────────────────────────┐
│  1. 联网搜索（DuckDuckGo）   │
│  2. 提取关键信息             │
│  3. 存储到知识库             │
│  4. 返回学习总结             │
└─────────────────────────────┘
        ↓
   🦞 学到了！
```

---

## 📊 知识库结构

```json
{
  "learned_responses": {},
  "web_learned": {},
  "reflection_log": [],
  "performance_metrics": {
    "total_responses": 0,
    "helpful_responses": 0,
    "improvements_made": 0,
    "web_learns": 0
  },
  "created_at": "2026-05-06"
}
```

---

## 🎯 示例输出

```
🦞 小龙虾开始学习: Python 编程语言
==================================================
[小龙虾] 正在联网搜索...
[小龙虾] 搜索: Python 编程语言
==================================================
🦞 小龙虾开始学习: 人工智能
==================================================
[小龙虾] 正在联网搜索...
[小龙虾] 搜索: 人工智能
==================================================
🦞 学习完成！

关于「Python 编程语言」，我学到了：
• Python 是一种高级编程语言
• Python 语法简洁，易于学习
• 广泛应用于 Web 开发、数据科学、AI等领域
• 拥有丰富的第三方库
```

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT License

---

<div align="center">

🦞 *小龙虾通过联网学习变得更聪明了！* 🦞

</div>
