# Phishing URL Detector

## Project Overview

The Phishing URL Detector is a web application developed using Python and Flask. It analyzes URLs and determines whether they are potentially suspicious based on several security features. The application calculates a risk score, explains the reasons behind the result, and provides security awareness tips to help users identify phishing websites.

---

## Features

- Analyze URL length
- Check HTTPS usage
- Detect IP addresses in URLs
- Detect suspicious words (login, bank, verify, secure, update, account)
- Detect hyphens in URLs
- Detect multiple subdomains
- Detect shortened URLs
- Calculate a risk score (0–100%)
- Explain why a URL is considered risky
- Display security awareness tips

---

## Technologies Used

- Python 3.11
- Flask
- HTML
- CSS

---

## Project Structure

```
Phishing-URL-Detector/
│
├── app.py
├── analyzer.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

---

## Installation

1. Clone the repository or download the project.

2. Install Flask:

```bash
pip install flask
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## How It Works

1. Enter a URL.
2. Click **Analyze**.
3. The system checks different security indicators.
4. A risk score is calculated.
5. The application explains why the URL is risky.
6. Security awareness tips are displayed.

---

## Risk Scoring

| Feature | Score |
|---------|-------|
| No HTTPS | +20 |
| Suspicious Word | +15 |
| Hyphen | +5 |
| Long URL | +10 |
| Multiple Subdomains | +10 |
| Shortened URL | +25 |
| IP Address | +30 |

Maximum score: **100**

---

## Security Awareness

- Always verify the website address.
- Use HTTPS whenever possible.
- Avoid clicking unknown links.
- Be careful with shortened URLs.
- Never enter personal information on suspicious websites.

---

## Author

Developed by **Ameer Aldaher**

Cybersecurity Project