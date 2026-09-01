import os
import sys
from openai import OpenAI
def main():
    api_key  = os.getenv("OPENAI_API_KEY")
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
    messages = [
        {"role": "system", "content": "你是一个简洁的中文助手。"},
    ]
    while True:
        #TODO: 用 input() 读用户输入，存到一个变量里
        user_input = input("\n你: ")
        # TODO: 判断输入是不是 q/exit，是就 break（放在 append 之前，别把 q 发给模型）
        if user_input.lower() in ["q", "exit"]:
            break
        # TODO: 把用户输入包成 {"role": "user", "content": ...} append 进 messages（格式抄 main.py）
        messages.append({"role": "user", "content": user_input})
        # TODO: 发请求：client.chat.completions.create(model=..., messages=messages)
        response = client.chat.completions.create(model=model, messages=messages)
        # TODO: 取出回复文本：response.choices[0].message.content
        reply = response.choices[0].message.content
        print("助手:", reply)
        # TODO: 打印回复
        print(reply)
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()

