import os
import sys

from openai import OpenAI


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")
    model = os.getenv("OPENAI_MODEL") or "gpt-4o-mini"

    # 没配好 key 就友好提示，而不是报一堆看不懂的错
    if not api_key or not base_url:
        print("还没有配置 API 信息，请编辑项目根目录的 .env 文件，填入：")
        print("  OPENAI_API_KEY=你公司中转站的 key")
        print("  OPENAI_BASE_URL=https://你的中转站地址/v1")
        print("  OPENAI_MODEL=中转站支持的模型名（可选，默认 gpt-4o-mini）")
        print("填完后重新运行：uv run --env-file .env main.py")
        sys.exit(1)

    client = OpenAI(api_key=api_key, base_url=base_url)

    print(f"使用模型：{model}")
    print("模型回复：", end="")
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "你是一个简洁的中文助手。"},
            {"role": "user", "content": "用三句话解释什么是langchain。"},
        ],
        stream=True,  # 流式输出：服务端每生成一段就推给我们，前端渲染打字机效果就靠它
    )
    for chunk in stream:
        # 每个 chunk 是一小段增量文本，这就是 SSE 打字机效果的数据源
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
