from flask import Flask, request, jsonify
from functions import send_email_gmail_api
from datetime import datetime
import os
import json
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# Load credentials from environment
CLIENT_SECRET = json.loads(os.getenv("CLIENT_SECRET"))
TOKEN = json.loads(os.getenv("TOKEN"))

@app.route("/send-email-gmail", methods=["POST"])
def send_email_api_gmail():
    data = request.get_json()
    receiver_email = data.get("receiver_email")

    if not receiver_email:
        return jsonify({"error": "receiver_email is required"}), 400

    result = send_email_gmail_api(
        receiver_email=receiver_email,
        subject="Your OTP Code",
        secret=CLIENT_SECRET,
        token=TOKEN
    )

    if result.get("success"):
        return jsonify({
            "message": f"An OTP has been sent to {receiver_email}.",
            "otp": result.get("otp"),
            "time_sent": result.get("time_sent")
        })
    else:
        return jsonify({"error": result.get("error")}), 400

@app.route("/status")
def status():
    return jsonify({
        "status": "OK",
        "timestamp": datetime.now().isoformat() + "Z"
    })

if __name__ == "__main__":
    app.run(debug=True)
