# 小龙虾智能助手 - 自我学习与反思技能

一个具备自我学习和自我反思能力的AI助手技能，支持联网主动学习。

## 功能特性

- **联网主动学习**：用户让小龙虾去学习什么时，自动联网搜索并学习相关知识
- **自我学习**：通过用户反馈学习新的问答对
- **自我反思**：自动分析回答质量并生成改进建议
- **知识库持久化**：将学习内容保存到JSON文件
- **相似查询匹配**：基于关键词匹配相似问题
- **性能追踪**：记录回答总数、有帮助回答数、改进次数等

## 文件说明

- `crayfish_skill.py` - 核心技能实现（包含联网学习）
- `example_usage.py` - 使用示例
- `crayfish_knowledge.json` - 自动生成的知识库文件

## 使用方法

### 1. 直接运行交互式模式

```bash
cd "E:\小龙虾技能"
python crayfish_skill.py
```

### 2. 运行示例代码

```bash
cd "E:\小龙虾技能"
python example_usage.py
```

### 3. 在代码中使用

```python
from crayfish_skill import CrayfishSkill

# 创建助手实例
crayfish = CrayfishSkill()

# 让小龙虾联网学习！
crayfish.learn_from_web("Python 是什么")

# 提问
response = crayfish.process_query("What is Python?")
print(response)

# 查看学习总结
summary = crayfish.get_learning_summary()
print(summary)
```

## 交互命令

- 输入问题 - 获得回答
- `learn <主题>` - 让小龙虾去学习某个主题（联网搜索）
- `feedback` - 提供反馈让小龙虾学习
- `summary` - 查看学习总结
- `quit` - 退出程序

## 主要方法

- `process_query(query)` - 处理用户问题
- `learn_from_web(topic)` - **联网主动学习**，搜索并学习主题相关内容
- `self_learn(query, response, feedback)` - 学习新的问答对
- `self_reflect(query, response)` - 反思回答质量
- `improve_response(response, reflection)` - 改进回答
- `get_learning_summary()` - 获取学习总结
- `provide_feedback(feedback)` - 提供反馈

## 联网学习的工作流程

当用户说 "去学习 XXX" 时，小龙虾会：

1. 联网搜索相关主题（使用多个搜索引擎）
2. 分析和提取有用的信息
3. 将学到的知识存储到知识库
4. 生成学习总结反馈给用户

## 知识库结构

```json
{
  "learned_responses": {},    // 学习到的问答对
  "web_learned": {},           // 联网学习到的知识
  "reflection_log": [],        // 反思记录
  "performance_metrics": {},   // 性能指标
  "created_at": "..."          // 创建时间
}
```

---

🦞 小龙虾通过联网学习变得更聪明了！
