# QR-Based Result Verification System

A simple FastAPI application that displays academic result details and a QR code for verification.

## Features
- Displays student result information from JSON data
- Generates a QR code image for result verification
- Uses a clean HTML template and CSS styling

## Run locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   python main.py
   ```
3. Open http://127.0.0.1:8000/

### Set the QR link
Set your hosted result URL before starting the app:

```bash
$env:RESULT_URL="https://your-hosted-result-url.example/results"
python main.py
```

You can also replace the `verification_url` value in `results.json`.
