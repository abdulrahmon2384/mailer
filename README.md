# EasyMailer API

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

A simple and efficient Flask-based API for sending emails using the Gmail API. Designed for easy integration into projects requiring email functionalities like OTP verification.

## Features

-   **Gmail API Integration:** Reliably send emails using the Gmail API.
-   **OTP Ready:** Includes a professional HTML template for sending One-Time Passwords (OTPs).
-   **Secure:** Uses environment variables for sensitive data and OAuth 2.0 for Gmail authentication.
-   **Easy to Use:** A simple API endpoint for quick integration.

## Prerequisites

-   Python 3.10+
-   `pip` for package installation
-   A Google account.

## Setup Instructions

Follow these steps to get the EasyMailer API up and running on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/abdulrahmon2384/easymailer.git
cd easymailer
```

### 2. Create and Activate a Virtual Environment

It's recommended to use a virtual environment to manage project dependencies.

-   **Linux/macOS:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
-   **Windows:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

### 3. Install Dependencies

Install all the required Python packages using `pip`.

```bash
pip install -r requirements.txt
```

### 4. Configure Google API Credentials & Environment

This project uses the Gmail API to send emails. You'll need to configure your own Google Cloud project and then populate the `.env` file.

#### Step 4.1: Get Your `client_secret.json`

1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
2.  Create a new project or select an existing one.
3.  Enable the **Gmail API** for your project. You can find it in the "APIs & Services" > "Library".
4.  Go to "APIs & Services" > "Credentials".
5.  Click on "+ CREATE CREDENTIALS" and select "OAuth client ID".
6.  If prompted, configure the OAuth consent screen. For "User Type", select "External" and fill in the required fields (app name, user support email, developer contact information). For scopes, you don't need to add any here. For test users, add your own Google account.
7.  For the "Application type", select "Desktop app".
8.  Give it a name (e.g., "Gmail API Client").
9.  Click "Create". A window will pop up with your client ID and client secret. Click "DOWNLOAD JSON" to download the credentials file.
10. Rename the downloaded file to `client_secret.json` and place it in the root directory of this project.

#### Step 4.2: Generate Your `token.json`

Now that you have your `client_secret.json`, you need to run the application once to authorize it and generate a `token.json` file.

1.  Run the Flask application:

    ```bash
    export FLASK_APP=main.py
    flask run
    ```

2.  In a separate terminal, send a POST request to the `/send-email-gmail` endpoint. **Make sure the `CLIENT_SECRET` and `TOKEN` variables in your `.env` file are empty for this step.**

    ```bash
    curl -X POST http://127.0.0.1:5000/send-email-gmail \
      -H "Content-Type: application/json" \
      -d '{"receiver_email": "your-email@example.com"}'
    ```

3.  Check the terminal where your Flask app is running. You will see a URL. Copy this URL and paste it into your web browser.
4.  Follow the instructions to authorize the application with your Google account.
5.  After successful authorization, a `token.json` file will be created in your project directory.

#### Step 4.3: Configure the `.env` File

The final step is to copy the contents of `client_secret.json` and `token.json` into your `.env` file.

1.  Create a `.env` file in the root of the project if it doesn't exist.
2.  Open the `.env` file in a text editor.
3.  Add two variables: `CLIENT_SECRET` and `TOKEN`.
4.  Copy the entire content of `client_secret.json` and paste it after `CLIENT_SECRET=`.
5.  Copy the entire content of `token.json` and paste it after `TOKEN=`.
6.  Save the `.env` file.

Your `.env` file should look something like this:

```
CLIENT_SECRET={"installed":{"client_id":"...", "project_id":"...", ...}}
TOKEN={"token":"...", "refresh_token":"...", ...}
```

### 5. Run the Application

You are now ready to run the application.

```bash
export FLASK_APP=main.py
flask run
```

The API will be available at `http://127.0.0.1:5000`.

## Usage

### API Endpoint

The API provides one endpoint for sending emails.

#### Send Email via Gmail API

-   **URL:** `/send-email-gmail`
-   **Method:** `POST`
-   **Headers:** `Content-Type: application/json`
-   **Body:**
    ```json
    {
      "receiver_email": "recipient@example.com"
    }
    ```

**Example `curl` Request:**

```bash
curl -X POST http://127.0.0.1:5000/send-email-gmail \
  -H "Content-Type: application/json" \
  -d '{"receiver_email": "recipient@example.com"}'
```

### Successful Response

A successful request will return a JSON object like this:

```json
{
  "message": "An OTP has been sent to recipient@example.com.",
  "otp": "123456",
  "time_sent": "2025-09-16T12:00:00.000000Z"
}
```

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue.