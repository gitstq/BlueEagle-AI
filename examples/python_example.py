"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 示例
官方网站: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 - 只需修改 base_url 即可零代码迁移
client = OpenAI(
    api_key="YOUR_API_KEY",       # 替换为你的蓝鹰API Key
    base_url="https://ahg.codes/v1"  # 蓝鹰AI网关地址
)


def basic_chat():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello! 请介绍一下蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7
    )
    print("回复:", response.choices[0].message.content)
    print("Token用量:", response.usage)


def streaming_chat():
    """流式输出示例"""
    print("流式输出: ", end="", flush=True)
    stream = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {"role": "user", "content": "写一首关于AI的短诗"}
        ],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def multi_turn_chat():
    """多轮对话示例"""
    messages = [
        {"role": "system", "content": "你是一个专业的技术顾问。"}
    ]

    # 第一轮
    messages.append({"role": "user", "content": "什么是API网关？"})
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    assistant_reply = response.choices[0].message.content
    print("助手:", assistant_reply)
    messages.append({"role": "assistant", "content": assistant_reply})

    # 第二轮
    messages.append({"role": "user", "content": "蓝鹰AI网关有什么优势？"})
    response = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
    print("助手:", response.choices[0].message.content)


def list_models():
    """查询可用模型列表"""
    models = client.models.list()
    print("可用模型列表:")
    for model in models.data:
        print(f"  - {model.id}")


if __name__ == "__main__":
    print("=" * 50)
    print("🦅 蓝鹰AI网关 Python SDK 示例")
    print("=" * 50)

    # 请先替换 YOUR_API_KEY 为你的实际API Key
    # 获取API Key: https://ahg.codes

    basic_chat()
    print()
    streaming_chat()
