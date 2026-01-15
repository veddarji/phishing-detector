import requests
import whois

def check_url(url):
    score = 0

    if not url.startswith("https"):
        score += 2

    try:
        domain = url.replace("https://","").replace("http://","").split("/")[0]
        data = whois.whois(domain)

        if data.creation_date:
            if isinstance(data.creation_date, list):
                age = data.creation_date[0]
            else:
                age = data.creation_date

            from datetime import datetime
            days = (datetime.now() - age).days
            if days < 180:
                score += 3
    except:
        score += 3

    if "-" in domain:
        score += 1

    return score


url = input("Enter website URL: ")
risk = check_url(url)

if risk >= 5:
    print("⚠️ High Risk - Possible Phishing Site")
elif risk >= 3:
    print("⚠️ Medium Risk")
else:
    print("✅ Website looks safe")
