import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("API_KEY")

print(api_key)

def call_zhipu_api(messages, model="glm-5"):
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    headers = {
        "Authorization": f'Bearer {api_key}',
        "Content-Type": "application/json"
    }
    print(headers)

    data = {
        "model": model,
        "messages": messages,
        "temperature": 1.0
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API调用失败: {response.status_code}, {response.text}")

# 使用示例
messages = [
    {"role": "user", "content": "你好，请介绍一下自己"}
]

result = call_zhipu_api(messages)
print(result['choices'][0]['message']['content'])
