# 🎣 Phishing Website Detector

A Python-based cybersecurity tool that analyzes a website and determines whether it is safe or potentially a phishing site.  
This tool helps protect users from fake websites that steal login credentials, banking details, and personal information.

---

## 🎯 Project Objective

Phishing is one of the most common cyber attacks in the world.  
Attackers create fake websites that look like:
- Banks  
- Payment gateways  
- Social media platforms  
- Email services  

Victims enter their usernames, passwords, or card details, and hackers steal them.

This tool helps users:
- Verify website legitimacy  
- Avoid fake login pages  
- Reduce the risk of cyber fraud  

---

## 🚀 Features

- Checks if a website uses HTTPS  
- Analyzes domain age  
- Detects suspicious domain patterns  
- Generates a phishing risk score  
- Flags high-risk websites  

---

## 🔬 How It Works

The tool uses multiple security checks:

1. HTTPS Check – Phishing websites often avoid HTTPS  
2. Domain Age – Phishing sites are usually very new  
3. Domain Structure – Fake sites often use strange or misleading domain names  
4. WHOIS Lookup – Used to check domain registration details  

Each risky behavior increases the phishing score.

The final score determines whether the website is:
- Safe  
- Medium Risk  
- High Risk (Phishing)  

---

## 📂 Project Structure

phishing-detector  
├── checker.py  
├── requirements.txt  
└── README.md  

---

## 🧪 Example Output

Enter website URL: https://paypa1-login.com  

⚠️ High Risk – Possible Phishing Website  

Enter website URL: https://google.com  

✅ Website looks safe  

---

## 🛠 Installation & Usage

Install dependencies  
pip install -r requirements.txt  

Run the tool  
python checker.py  

---

## 🔬 Technologies Used

Python  
Requests  
WHOIS lookup  
Domain analysis  
Cybersecurity heuristics  

---

## 🎓 What This Project Demonstrates

This project shows:
- Phishing detection logic  
- Web security analysis  
- Domain reputation checking  
- Defensive cybersecurity techniques  

These are real skills used by:
- Banks  
- Browsers  
- Cybersecurity companies  
- Anti-fraud systems  

---

## 📌 Future Enhancements

- Blacklist checking  
- Machine learning detection  
- Browser extension  
- Web interface  
- Email phishing scanner  

---

## 👨‍💻 Author

Ved Darji  
Cybersecurity & Computer Engineering Student  
Focus: Web Security, Ethical Hacking, Fraud Detection  
