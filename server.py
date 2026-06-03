from flask import Flask
import requests

app = Flask(__name__)

API_KEY = "R3qvMUhQwXKP3siLZ6kLyGBnEQmh1C6f"   # ← CHANGE THIS

@app.route('/webhook', methods=['POST'])
def webhook():
    return "OK", 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
