def build_analysis_prompt(requirement: str) -> str:
    return f"""请分析以下需求并输出结构化内容：

{requirement}

输出：
1. 功能模块
2. 用例
3. 业务流程
4. 风险
"""
