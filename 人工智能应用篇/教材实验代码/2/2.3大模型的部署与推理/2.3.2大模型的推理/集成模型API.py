import requests

def query_model(prompt, api_url="http://localhost:8000/generate", max_tokens=100):
    """
    调用模型的API进行推理
    :param prompt: 输入提示词
    :param api_url: 模型的API地址
    :param max_tokens: 最大输出长度
    :return: 模型生成的文本
    """
    # 构造请求数据
    payload = {
        "prompt": prompt,
        "max_tokens": max_tokens,
        "temperature": 0.7,
        "top_p": 0.9
    }

    # 发送POST请求到API
    response = requests.post(api_url, json=payload)

    # 检查响应状态
    if response.status_code == 200:
        return response.json().get("text", "")
    else:
        print(f"Error: {response.status_code}, {response.text}")
        return None

# 示例调用
result = query_model("What are the benefits of using large language models?")
print("Model Output:", result)

# 用于聊天机器人
def chatbot_response(user_input):
    # 调用API获取模型响应
    response = query_model(prompt=user_input)
    return f"Chatbot: {response}"

# 示例聊天
user_message = "Explain the advantages of Python."
print(chatbot_response(user_message))


# 用于自动报告生成
def generate_report(data):
    # 使用模型生成摘要报告
    prompt = f"Summarize the following data into a report:\n{data}"
    report = query_model(prompt=prompt, max_tokens=500)
    return report

# 示例数据
data = "The sales in Q4 increased by 25%, while the expenses decreased by 10%..."
print(generate_report(data))