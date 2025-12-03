# AI Chatbot with Google Gemini

A beautiful, modern web-based AI chatbot powered by Google's Gemini API, featuring a responsive chat interface with real-time interactions.

## Features

- 🤖 Powered by Google Gemini 2.5 Flash model for advanced AI responses
- 💬 Real-time chat interface with instant message delivery
- 🎨 Modern, responsive UI with smooth animations and gradient backgrounds
- ⚡ Fast and efficient API integration using Flask and Google Generative AI
- 📱 Mobile-friendly design with adaptive layouts
- 🔄 Typing indicators for enhanced user experience
- 🛡️ Error handling with user-friendly messages
- 🎯 Message validation and input sanitization
- 🔐 User authentication with login and signup functionality
- 🗂️ Session management for secure user sessions

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- A Google Gemini API key (obtain from [Google AI Studio](https://makersuite.google.com/app/apikey))

### 1. Clone or Download the Repository

Download the project files to your local machine.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key and Secret Key

Update the `GEMINI_API_KEY` variable in `main.py` with your actual API key:

```python
GEMINI_API_KEY = "your_actual_api_key_here"
```

For production, use environment variables:

```bash
export GEMINI_API_KEY="your_actual_api_key_here"
export FLASK_SECRET_KEY="your_secure_secret_key_here"
```

Update `main.py` to load from environment variables:

```python
import os
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
app.secret_key = os.getenv("FLASK_SECRET_KEY", "default_secret_key")
```

### 4. Run the Application

```bash
python main.py
```

### 5. Access the Chatbot

Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. Open your web browser and navigate to `http://localhost:5000`.
2. If not logged in, you'll be redirected to the login page. Sign up for a new account or log in with existing credentials.
3. Once logged in, you'll be redirected to the chat interface.
4. Type your message in the input field.
5. Press Enter or click the Send button.
6. Wait for the AI response (typing indicator will show).
7. Continue the conversation!

## Testing

The project includes a test file to verify Gemini API integration:

### Run Tests

```bash
python test.py
```

This will test the API connection and generate a sample response.

## Project Structure

```
AI-CHAT_BOT/
├── main.py              # Flask backend server with API endpoints
├── test.py              # Test script for Gemini API integration
├── users.json           # User data storage for authentication
├── templates/
│   ├── index.html       # Frontend chat interface with CSS and JavaScript
│   └── login.html       # Login and signup page
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── chatbot/             # Additional chatbot-related files (if any)
```

## API Endpoints

### GET /

Renders the main chat interface if logged in, otherwise redirects to login.

**Response:** HTML page with chat UI or redirect to /login.

### GET /login

Renders the login and signup page.

**Response:** HTML page with login/signup form.

### POST /do_login

Handles user login.

**Request Body:**
```json
{
  "username": "your_username",
  "password": "your_password"
}
```

**Response (Success):**
```json
{
  "success": true
}
```

**Response (Error):**
```json
{
  "error": "Invalid credentials"
}
```

**Status Codes:**
- 200: Success
- 400: Bad Request

### POST /do_signup

Handles user signup.

**Request Body:**
```json
{
  "username": "new_username",
  "password": "new_password"
}
```

**Response (Success):**
```json
{
  "success": true
}
```

**Response (Error):**
```json
{
  "error": "Username already exists"
}
```

**Status Codes:**
- 200: Success
- 400: Bad Request

### POST /chat

Processes user messages and returns AI responses (requires login).

**Request Body:**
```json
{
  "message": "Your message here"
}
```

**Response (Success):**
```json
{
  "response": "AI generated response"
}
```

**Response (Error):**
```json
{
  "error": "Error description"
}
```

**Status Codes:**
- 200: Success
- 400: Bad Request (empty message)
- 500: Internal Server Error

## Error Handling

The application includes comprehensive error handling:

- **API Key Issues:** Check your Gemini API key configuration
- **Network Errors:** Ensure stable internet connection
- **Invalid Input:** Messages are validated before processing
- **Rate Limits:** Handle API rate limiting gracefully
- **Server Errors:** Generic error messages with logging

## API Configuration



**Security Note:** Never commit API keys or secret keys to version control. Use environment variables for production deployments.

## Technologies Used

- **Backend**: Flask 3.0.0 (Python web framework)
- **AI Model**: Google Gemini 2.5 Flash via google-generativeai 0.8.3
- **CORS Support**: Flask-CORS 4.0.0 for cross-origin requests
- **Frontend**: Pure HTML5, CSS3, and JavaScript (ES6+)
- **Styling**: Modern CSS with gradients, animations, and responsive design
- **Deployment**: Can be deployed on any server supporting Python/Flask

## Notes

- The chatbot uses the Gemini 2.5 Flash model for generating high-quality responses
- All messages are processed in real-time with minimal latency
- The interface includes typing indicators and smooth animations for better UX
- Messages are stored temporarily in the browser session
- The application runs on port 5000 by default (configurable in main.py)
- For production deployment, consider using Gunicorn or uWSGI as WSGI server

