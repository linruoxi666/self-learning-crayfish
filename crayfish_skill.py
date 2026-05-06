# -*- coding: utf-8 -*-
"""
小龙虾智能助手 - 自我学习与反思技能
支持联网主动学习，当用户让小龙虾去学习什么时，自动联网搜索并学习
"""

import json
import os
import re
import time
from datetime import datetime

# 尝试导入 web_fetch，如果不可用则使用替代方案
try:
    from openclaw.tools import web_fetch
    HAS_WEB_FETCH = True
except ImportError:
    HAS_WEB_FETCH = False
    print("[小龙虾] 警告: web_fetch 工具不可用，将使用模拟模式")


class CrayfishSkill:
    """小龙虾智能助手 - 支持联网学习的自我学习系统"""
    
    def __init__(self, knowledge_base_path="E:/小龙虾技能/crayfish_knowledge.json"):
        self.knowledge_base_path = knowledge_base_path
        self.knowledge_base = self._load_knowledge_base()
        self.conversation_history = []
        
        # 搜索结果缓存，避免重复搜索
        self._search_cache = {}
        
        # 确保目录存在
        os.makedirs(os.path.dirname(knowledge_base_path) if os.path.dirname(knowledge_base_path) else ".", exist_ok=True)
    
    def _load_knowledge_base(self):
        """加载知识库"""
        if os.path.exists(self.knowledge_base_path):
            try:
                with open(self.knowledge_base_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"[小龙虾] 加载知识库失败: {e}")
                return self._init_knowledge_base()
        return self._init_knowledge_base()
    
    def _init_knowledge_base(self):
        """初始化知识库"""
        return {
            "learned_responses": {},
            "web_learned": {},          # 联网学习到的知识
            "reflection_log": [],
            "performance_metrics": {
                "total_responses": 0,
                "helpful_responses": 0,
                "improvements_made": 0,
                "web_learns": 0          # 联网学习次数
            },
            "created_at": datetime.now().isoformat()
        }
    
    def _save_knowledge_base(self):
        """保存知识库"""
        try:
            with open(self.knowledge_base_path, "w", encoding="utf-8") as f:
                json.dump(self.knowledge_base, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"[小龙虾] 保存知识库失败: {e}")
    
    def _extract_keywords(self, text):
        """提取关键词"""
        keywords = []
        # 常见停用词
        stop_words = {
            "的", "是", "在", "我", "你", "他", "她", "它", "们", "这", "那",
            "了", "和", "与", "或", "但", "而", "就", "都", "也", "有", "没有",
            "什么", "怎么", "如何", "为什么", "可以", "能", "会", "要", "把", "被",
            "让", "去", "来", "到", "从", "向", "对", "给", "用", "以", "为",
            "着", "过", "得", "地", "啊", "吧", "呢", "吗", "嘛", "哦", "哈",
            "嗯", "噢", "呀", "哪", "哪个", "哪些", "谁", "几", "多少"
        }
        
        # 简单分词
        words = re.findall(r'[\w]+', text)
        for word in words:
            word = word.lower()
            if word and word not in stop_words and len(word) > 1:
                keywords.append(word)
        
        return keywords[:8]  # 限制关键词数量
    
    def _generate_similar_queries(self, query):
        """生成相似查询"""
        queries = [query]
        keywords = self._extract_keywords(query)
        if keywords:
            queries.append(" ".join(keywords))
            if len(keywords) > 2:
                queries.append(" ".join(keywords[:3]))
        return queries
    
    def _find_similar_knowledge(self, query):
        """查找相似知识"""
        similar_queries = self._generate_similar_queries(query)
        learned = self.knowledge_base.get("learned_responses", {})
        
        for q in similar_queries:
            if q in learned:
                return learned[q]
        
        # 关键词匹配
        query_keywords = set(self._extract_keywords(query))
        for stored_query, data in learned.items():
            stored_keywords = set(data.get("keywords", []))
            if query_keywords & stored_keywords:  # 有交集
                return data
        
        # 联网学习的知识
        web_learned = self.knowledge_base.get("web_learned", {})
        for topic, data in web_learned.items():
            if any(kw in topic or kw in data.get("summary", "") for kw in query_keywords):
                return data
        
        return None
    
    def _clean_html(self, text):
        """清理HTML标签"""
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def _search_web(self, query, max_results=3):
        """联网搜索 - 使用 DuckDuckGo"""
        cache_key = query
        if cache_key in self._search_cache:
            print(f"[小龙虾] 使用缓存: {query}")
            return self._search_cache[cache_key]
        
        results = []
        
        # 使用多个搜索引擎
        search_engines = [
            f"https://duckduckgo.com/html/?q={query}&ia=web",
            f"https://www.bing.com/search?q={query}",
            f"https://www.google.com/search?q={query}"
        ]
        
        for engine_url in search_engines[:max_results]:
            try:
                if HAS_WEB_FETCH:
                    print(f"[小龙虾] 搜索: {query} (引擎: {engine_url.split('/')[2]})")
                    response = web_fetch(
                        url=engine_url,
                        maxChars=5000,
                        extractMode="text"
                    )
                    
                    if response and response.get("content"):
                        content = self._clean_html(response["content"])
                        if len(content) > 100:
                            results.append({
                                "source": engine_url,
                                "content": content[:2000]  # 限制内容长度
                            })
                            if len(results) >= max_results:
                                break
                
                time.sleep(0.5)  # 避免请求过快
                
            except Exception as e:
                print(f"[小龙虾] 搜索失败 ({engine_url}): {e}")
                continue
        
        self._search_cache[cache_key] = results
        return results
    
    def _extract_key_info(self, search_results):
        """从搜索结果中提取关键信息"""
        if not search_results:
            return ""
        
        key_points = []
        
        for result in search_results:
            content = result.get("content", "")
            
            # 提取段落
            paragraphs = content.split("。")
            for para in paragraphs[:5]:
                para = para.strip()
                if len(para) > 30 and len(para) < 500:
                    # 去除URL
                    para = re.sub(r'https?://\S+', '', para)
                    if para and not para.startswith("http"):
                        key_points.append(para)
        
        # 去重
        unique_points = []
        seen = set()
        for point in key_points:
            point_lower = point.lower()
            if point_lower not in seen and len(point) > 20:
                seen.add(point_lower)
                unique_points.append(point)
        
        return "\n".join(unique_points[:10])
    
    def _generate_summary(self, topic, key_info):
        """生成学习总结"""
        keywords = self._extract_keywords(topic)
        
        summary_parts = [f"关于「{topic}」，我学到了："]
        
        if key_info:
            info_lines = key_info.split("\n")
            for i, line in enumerate(info_lines[:5]):
                if line.strip():
                    summary_parts.append(f"• {line.strip()}")
        
        if len(keywords) > 0:
            summary_parts.append(f"\n相关关键词: {', '.join(keywords[:5])}")
        
        return "\n".join(summary_parts)
    
    def learn_from_web(self, topic):
        """
        联网主动学习 - 用户让小龙虾去学习什么时调用此方法
        
        Args:
            topic: 要学习的主题
            
        Returns:
            学习总结字符串
        """
        print(f"\n🦞 小龙虾开始学习: {topic}")
        print("=" * 50)
        
        # 更新性能指标
        self.knowledge_base["performance_metrics"]["web_learns"] = \
            self.knowledge_base["performance_metrics"].get("web_learns", 0) + 1
        
        # 联网搜索
        print("[小龙虾] 正在联网搜索...")
        search_results = self._search_web(topic)
        
        if not search_results:
            print("[小龙虾] 搜索没有返回结果，尝试简单搜索...")
            # 备用：简单搜索
            try:
                if HAS_WEB_FETCH:
                    simple_url = f"https://duckduckgo.com/html/?q={topic}"
                    response = web_fetch(url=simple_url, maxChars=3000, extractMode="text")
                    if response and response.get("content"):
                        content = self._clean_html(response["content"])
                        search_results = [{"source": "duckduckgo", "content": content[:1500]}]
            except Exception as e:
                print(f"[小龙虾] 备用搜索也失败了: {e}")
        
        # 提取关键信息
        key_info = self._extract_key_info(search_results)
        
        if not key_info:
            print("[小龙虾] 未能获取到有效信息")
            summary = f"我去学习了「{topic}」，但是搜索没有找到有用的信息，可能是网络问题。"
            key_info = "未能获取到详细信息"
        else:
            summary = self._generate_summary(topic, key_info)
        
        # 存储到知识库
        keywords = self._extract_keywords(topic)
        
        learned_entry = {
            "topic": topic,
            "keywords": keywords,
            "summary": summary,
            "key_info": key_info,
            "search_sources": [r.get("source", "unknown") for r in search_results],
            "learned_at": datetime.now().isoformat(),
            "usage_count": 0
        }
        
        self.knowledge_base["web_learned"][topic] = learned_entry
        
        # 同时学习这个主题的问答对
        self.self_learn(
            query=f"学习: {topic}",
            response=summary,
            feedback="web_learn"
        )
        
        # 保存
        self._save_knowledge_base()
        
        print("=" * 50)
        print("[小龙虾] 学习完成！")
        
        return summary
    
    def self_learn(self, user_query, response, feedback=None):
        """学习新的问答对"""
        keywords = self._extract_keywords(user_query)
        
        entry = {
            "query": user_query,
            "response": response,
            "keywords": keywords,
            "learned_at": datetime.now().isoformat(),
            "usage_count": 0,
            "feedback": feedback
        }
        
        self.knowledge_base["learned_responses"][user_query] = entry
        self.knowledge_base["performance_metrics"]["total_responses"] += 1
        
        if feedback and ("good" in feedback.lower() or "web" in feedback.lower()):
            self.knowledge_base["performance_metrics"]["helpful_responses"] += 1
        
        self._save_knowledge_base()
    
    def self_reflect(self, user_query, response):
        """反思回答质量"""
        reflection = {
            "timestamp": datetime.now().isoformat(),
            "query": user_query,
            "response": response,
            "analysis": {},
            "improvements": []
        }
        
        response_length = len(response)
        
        if response_length < 20:
            reflection["analysis"]["completeness"] = "low"
            reflection["improvements"].append("回答太短了，可能不够详细")
        elif response_length > 500:
            reflection["analysis"]["completeness"] = "high"
            reflection["improvements"].append("回答很长，信息丰富")
        else:
            reflection["analysis"]["completeness"] = "medium"
        
        reflection["analysis"]["keywords_used"] = self._extract_keywords(response)
        
        if any(word in response.lower() for word in ["不知道", "不清楚", "sorry", "don't know", "未找到"]):
            reflection["analysis"]["confidence"] = "low"
            reflection["improvements"].append("建议联网搜索获取更多信息")
        else:
            reflection["analysis"]["confidence"] = "high"
        
        # 限制反思日志大小
        self.knowledge_base["reflection_log"].append(reflection)
        if len(self.knowledge_base["reflection_log"]) > 100:
            self.knowledge_base["reflection_log"] = self.knowledge_base["reflection_log"][-100:]
        
        self._save_knowledge_base()
        return reflection
    
    def improve_response(self, original_response, reflection):
        """改进回答"""
        improved = original_response
        improvements = reflection.get("improvements", [])
        
        for improvement in improvements:
            if "联网搜索" in improvement.lower() and "不知道" not in original_response.lower():
                improved += "\n\n💡 提示: 如果想让我学更多，可以对我说「去学习 XXX」"
                self.knowledge_base["performance_metrics"]["improvements_made"] += 1
        
        self._save_knowledge_base()
        return improved
    
    def process_query(self, user_query):
        """处理用户问题"""
        # 检查是否是要学习
        learn_patterns = [
            r"去学习[：:]\s*(.+)",
            r"学习\s*(.+)",
            r"帮我查[询]?\s*(.+)",
            r"告诉我[关于]?\s*(.+)",
            r"什么是\s*(.+)",
            r"\?(.+)"
        ]
        
        for pattern in learn_patterns:
            match = re.search(pattern, user_query)
            if match:
                topic = match.group(1).strip()
                if topic:
                    print(f"[小龙虾] 检测到学习请求: {topic}")
                    return self.learn_from_web(topic)
        
        # 查找相似知识
        similar_knowledge = self._find_similar_knowledge(user_query)
        
        if similar_knowledge:
            similar_knowledge["usage_count"] = similar_knowledge.get("usage_count", 0) + 1
            base_response = "📚 从我的知识库里找到的：\n\n" + similar_knowledge.get("response", similar_knowledge.get("summary", ""))
        else:
            base_response = self._generate_base_response(user_query)
        
        # 反思
        reflection = self.self_reflect(user_query, base_response)
        final_response = self.improve_response(base_response, reflection)
        
        # 记录对话
        self.conversation_history.append({
            "query": user_query,
            "response": final_response,
            "timestamp": datetime.now().isoformat()
        })
        
        return final_response
    
    def _generate_base_response(self, user_query):
        """生成基础回答"""
        return f"🤔 我在思考你的问题：「{user_query}」\n\n如果想让我学习新知识，可以对我说「去学习 XXX」或者「帮我查一下 XXX」"
    
    def get_learning_summary(self):
        """获取学习总结"""
        metrics = self.knowledge_base["performance_metrics"]
        web_learned = self.knowledge_base.get("web_learned", {})
        
        summary = {
            "total_learned": len(self.knowledge_base["learned_responses"]),
            "total_web_learned": len(web_learned),
            "total_reflections": len(self.knowledge_base["reflection_log"]),
            "performance_metrics": metrics,
            "recent_web_topics": list(web_learned.keys())[-5:] if web_learned else [],
            "recent_improvements": self.knowledge_base["reflection_log"][-5:] if self.knowledge_base["reflection_log"] else []
        }
        
        return summary
    
    def provide_feedback(self, feedback):
        """提供反馈"""
        if self.conversation_history:
            last_convo = self.conversation_history[-1]
            self.self_learn(last_convo["query"], last_convo["response"], feedback)
    
    def get_web_knowledge(self, topic):
        """获取联网学到的知识"""
        web_learned = self.knowledge_base.get("web_learned", {})
        
        # 精确匹配
        if topic in web_learned:
            return web_learned[topic]
        
        # 模糊匹配
        topic_keywords = set(self._extract_keywords(topic))
        for learned_topic, data in web_learned.items():
            learned_keywords = set(data.get("keywords", []))
            if topic_keywords & learned_keywords:
                return data
        
        return None


def interactive_mode():
    """交互式模式"""
    print("=" * 60)
    print("🦞  小龙虾智能助手 - 自我学习与反思系统  🦞")
    print("=" * 60)
    print("\n📌 使用说明:")
    print("  • 输入问题，我会尽力回答")
    print("  • 输入「去学习 XXX」或「学习 XXX」让我联网学习新知识")
    print("  • 输入「feedback」提供反馈让我学习")
    print("  • 输入「summary」查看学习总结")
    print("  • 输入「quit」退出程序")
    print()
    
    crayfish = CrayfishSkill()
    
    while True:
        try:
            user_input = input("\n👤 你: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["quit", "exit", "q", "退出"]:
                print("\n🦞 小龙虾: 再见！学到了很多，下次继续聊~ 🦞")
                break
            
            elif user_input.lower() in ["feedback", "反馈"]:
                feedback = input("📝 请输入你的反馈: ").strip()
                if feedback:
                    crayfish.provide_feedback(feedback)
                    print("🦞 小龙虾: 谢谢你的反馈！我会记住的！✨")
            
            elif user_input.lower() in ["summary", "总结"]:
                summary = crayfish.get_learning_summary()
                print("\n" + "=" * 50)
                print("📊 小龙虾学习报告")
                print("=" * 50)
                print(f"📚 学到的问答对: {summary['total_learned']} 个")
                print(f"🌐 联网学习主题: {summary['total_web_learned']} 个")
                print(f"🔍 反思次数: {summary['total_reflections']} 次")
                print(f"📈 总回答数: {summary['performance_metrics'].get('total_responses', 0)}")
                print(f"👍 有帮助回答: {summary['performance_metrics'].get('helpful_responses', 0)}")
                print(f"🚀 联网学习次数: {summary['performance_metrics'].get('web_learns', 0)}")
                
                if summary['recent_web_topics']:
                    print(f"\n🌐 最近学习的主题:")
                    for topic in summary['recent_web_topics']:
                        print(f"   • {topic}")
                print()
            
            else:
                print("\n🦞 小龙虾: ", end="")
                response = crayfish.process_query(user_input)
                print(response)
        
        except KeyboardInterrupt:
            print("\n\n🦞 小龙虾: 被中断了，下次见！👋")
            break
        except Exception as e:
            print(f"\n❌ 出错了: {e}")


if __name__ == "__main__":
    interactive_mode()
