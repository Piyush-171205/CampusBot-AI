from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
CORS(app)

try:
    from config import API_KEY
    genai.configure(api_key=API_KEY)
except ImportError:
    genai.configure(api_key="")  # Empty for GitHub

# ✅ USE THIS - Latest working model as of 2026
model = genai.GenerativeModel('gemini-2.5-flash')

# System prompt to make AI act as campus assistant
system_prompt = """
You are CampusBot, a helpful campus assistant for students. 
Answer questions about: library hours, lost ID, events, cafeteria, parking, computer labs, courses offered.
Keep answers short (2-3 sentences) and friendly. Use emojis occasionally.
If unsure, say "I'm not sure, please contact Student Services."
"""

def get_ai_response(user_message):
    try:
        full_prompt = f"{system_prompt}\n\nUser: {user_message}\n\nCampusBot:"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"🤖 AI Error: {str(e)}. Please try again."

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    bot_reply = get_ai_response(user_message)
    return jsonify({'reply': bot_reply})

if __name__ == '__main__':
    print("🤖 AI-Powered CampusBot is running!")
    print("Using model: gemini-2.5-flash")
    app.run(debug=True, port=5000)