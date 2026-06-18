from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message', '')

        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": user_message,
                "stream": False
            }
        )

        data = response.json()

        return jsonify({
            "reply": data.get("response", "No response")
        })

    except Exception as e:
        return jsonify({
            "reply": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)