# -*- coding: utf-8 -*-
"""
小龙虾智能助手 - 使用示例
展示如何让小龙虾联网学习
"""

from crayfish_skill import CrayfishSkill


def main():
    print("=" * 60)
    print("🦞  小龙虾智能助手 - 联网学习演示  🦞")
    print("=" * 60)
    
    # 创建助手实例
    crayfish = CrayfishSkill()
    
    # 演示1：让小龙虾联网学习
    print("\n📚 演示1：让小龙虾去学习「Python编程语言」")
    print("-" * 50)
    result = crayfish.learn_from_web("Python 编程语言")
    print(result)
    
    # 演示2：学习另一个主题
    print("\n📚 演示2：让小龙虾去学习「人工智能」")
    print("-" * 50)
    result = crayfish.learn_from_web("人工智能 AI 机器学习")
    print(result)
    
    # 演示3：查看学到的知识
    print("\n📚 演示3：查看学到的知识")
    print("-" * 50)
    knowledge = crayfish.get_web_knowledge("Python")
    if knowledge:
        print(f"主题: {knowledge['topic']}")
        print(f"关键词: {', '.join(knowledge.get('keywords', []))}")
        print(f"学习时间: {knowledge['learned_at']}")
    
    # 演示4：普通问答（使用已学知识）
    print("\n📚 演示4：普通问答")
    print("-" * 50)
    query = "什么是 Python"
    response = crayfish.process_query(query)
    print(f"问: {query}")
    print(f"答: {response}")
    
    # 演示5：学习总结
    print("\n📚 演示5：查看学习总结")
    print("-" * 50)
    summary = crayfish.get_learning_summary()
    print(f"学到的问答对: {summary['total_learned']} 个")
    print(f"联网学习主题: {summary['total_web_learned']} 个")
    print(f"总回答数: {summary['performance_metrics']['total_responses']}")
    print(f"联网学习次数: {summary['performance_metrics']['web_learns']}")
    
    print("\n" + "=" * 60)
    print("🦞 演示完成！知识库已保存到 crayfish_knowledge.json")
    print("=" * 60)


if __name__ == "__main__":
    main()
