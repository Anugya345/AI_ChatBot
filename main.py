from flask import Flask, render_template, request, jsonify, session, redirect
from flask_cors import CORS
import google.generativeai as genai
import json
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a secure key in production
CORS(app)

# Load users from JSON file
def load_users():
    if os.path.exists('users.json'):
        with open('users.json', 'r') as f:
            return json.load(f)
    return {}

# Save users to JSON file
def save_users(users):
    with open('users.json', 'w') as f:
        json.dump(users, f, indent=4)

users = load_users()

# Configure Gemini API
GEMINI_API_KEY = "ENTER YOUR_API_KEY_HERE"
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

@app.route('/')
def index():
    if 'username' in session:
        return render_template('index.html')
    else:
        return redirect('/login')

@app.route('/login')
def login():
    return render_template('login.html')



@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '')

        if not user_message:
            return jsonify({'error': 'Message is required'}), 400

        # Get response from Gemini
        response = model.generate_content(user_message)

        return jsonify({
            'response': response.text
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/do_login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')

    if username in users and users[username] == password:
        session['username'] = username
        return jsonify({'success': True})
    else:
        return jsonify({'error': 'Invalid credentials'})

@app.route('/do_signup', methods=['POST'])
def do_signup():
    username = request.form.get('username')
    password = request.form.get('password')

    if username in users:
        return jsonify({'error': 'Username already exists'})
    else:
        users[username] = password
        save_users(users)
        session['username'] = username
        return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

