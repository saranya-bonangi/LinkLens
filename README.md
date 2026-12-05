
# LinkLens 🔍
### Intelligent Phishing & Malicious URL Analyzer

LinkLens is a web-based application that analyzes URLs and identifies potentially suspicious links using rule-based checks.

## Features
- URL validation
- Detection of suspicious keywords
- Shortened URL detection
- IP address detection
- Risk score calculation
- LOW, MEDIUM, and HIGH risk classification
- Scan history stored using SQLite
- Dashboard with scan statistics
- Delete individual scans or clear scan history

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/saranya-bonangi/LinkLens.git
   ```

2. Open the project folder:
   ```bash
   cd LinkLens
   ```

3. Create a virtual environment:
   ```bash
   py -m venv venv
   ```

4. Activate it on Windows:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:
   ```bash
   py app.py
   ```

7. Open in your browser:
   http://127.0.0.1:5000

## Disclaimer
LinkLens uses basic rule-based checks for educational purposes. A low risk score does not guarantee that a URL is safe.

## Author
Bonangi Saranyasai
## Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Scan History
![Scan History](screenshots/history.png)
