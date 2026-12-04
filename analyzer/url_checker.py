import re

def analyze_url(url):

    risk_score = 0
    warnings = []

    if url.startswith("https://") or url.startswith("http://"):
        url_status = "Valid"
    else:
        url_status = "Invalid"
        risk_score += 10

    if "@" in url:
        warnings.append("@ symbol detected")
        risk_score += 25

    if "bit.ly" in url or "tinyurl.com" in url:
        warnings.append("Shortened URL detected")
        risk_score += 20

    if re.search(r"https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", url):
        warnings.append("IP address detected")
        risk_score += 30

    suspicious_keywords = [
        "login", "verify", "password", "account", "update"
    ]

    for word in suspicious_keywords:
        if word in url.lower():
            warnings.append("Suspicious keyword: " + word)
            risk_score += 10

    risk_score = min(risk_score, 100)

    if risk_score <= 20:
        risk_level = "LOW"
    elif risk_score <= 50:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return {
        "url": url,
        "url_status": url_status,
        "warnings": warnings,
        "risk_score": risk_score,
        "risk_level": risk_level
    }


if __name__ == "__main__":
    user_url = input("Enter a URL: ")
    result = analyze_url(user_url)
    print(result)