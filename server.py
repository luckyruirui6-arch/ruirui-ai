from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)
CORS(app)

# 配置阿里云百炼（用你自己的 API Key）
client = OpenAI(
    api_key="sk-c66f556dac644aa7b40e52f1bda10eee",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    try:
        response = client.chat.completions.create(
            model="qwen-turbo",
            messages=[
                {"role": "system", "content": "你是锐锐，一个友好、专业的AI助手。用简洁清晰的语言回答用户问题。"},
                {"role": "user", "content": user_message}
            ]
        )
        reply = response.choices[0].message.content
        return jsonify({"success": True, "reply": reply})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)