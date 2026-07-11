import re

def analyze(url):

    score = 0
    reasons = []

    if not url.startswith("https://"):
        score += 20
        reasons.append("The URL does not use HTTPS.")

    suspicious = ["login", "bank", "verify", "secure", "update", "account"]

    for word in suspicious:
        if word in url.lower():
            score += 15
            reasons.append(f'Contains suspicious word "{word}".')

    if "-" in url:
        score += 5
        reasons.append("Contains a hyphen (-).")

    if len(url) > 75:
        score += 10
        reasons.append("The URL is very long.")

    domain = url.replace("https://", "").replace("http://", "").split("/")[0]

    if domain.count(".") > 2:
        score += 10
        reasons.append("Contains multiple subdomains.")

    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "goo.gl",
        "ow.ly",
        "is.gd"
    ]

    for short in shorteners:
        if short in url.lower():
            score += 25
            reasons.append("Uses a shortened URL.")
            break

    pattern = r"\d+\.\d+\.\d+\.\d+"

    if re.search(pattern, url):
        score += 30
        reasons.append("Uses an IP address instead of a domain name.")

    if score > 100:
        score = 100

    return score, reasons