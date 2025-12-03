from google import genai

GEMINI_API_KEY = "ENTER YOUR_API_KEY_HERE"
client = genai.Client(api_key=GEMINI_API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
)

print(response.text)