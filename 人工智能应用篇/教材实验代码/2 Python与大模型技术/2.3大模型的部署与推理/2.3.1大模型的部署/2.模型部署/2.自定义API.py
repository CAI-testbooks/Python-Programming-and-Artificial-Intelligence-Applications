from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# vLLM服务地址
VLLM_API_URL = "http://localhost:8000/v1/completions"

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    prompt = data.get("prompt", "")

    # 请求vLLM API
    vllm_response = requests.post(VLLM_API_URL, json={
        "model": "mistralai/Mistral-7B-v0.1",
        "prompt": prompt,
        "max_tokens": 100
    })

    # 转发vLLM的响应
    return jsonify(vllm_response.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
