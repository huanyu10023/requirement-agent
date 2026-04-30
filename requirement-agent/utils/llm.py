from config import OPENAI_API_KEY

def call_llm(prompt: str) -> str:
    # ===== 简化版（无需API也能跑）=====
    # 如果你配置了 OPENAI_API_KEY，可以自行接入真实LLM
    if not OPENAI_API_KEY:
        return f"""# 功能模块

## 1. 用户管理
- 注册
- 登录

## 2. 核心功能
- {prompt[:30]}...

# 用例
- 用户注册
- 用户操作系统

# 业务流程
1. 用户进入系统
2. 执行功能
3. 系统返回结果

# 风险
- 需求不清晰
- 并发问题
"""

    # ===== 如需接入OpenAI，取消注释 =====
    # from openai import OpenAI
    # client = OpenAI(api_key=OPENAI_API_KEY)
    # response = client.chat.completions.create(
    #     model="gpt-4o-mini",
    #     messages=[
    #         {"role": "system", "content": "你是系统分析师"},
    #         {"role": "user", "content": prompt}
    #     ]
    # )
    # return response.choices[0].message.content
