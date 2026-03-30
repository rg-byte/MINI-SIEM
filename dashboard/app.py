from flask import Flask, render_template
import os

app = Flask(__name__)

def get_severity(alert):
    if "SQL Injection" in alert or "XSS" in alert:
        return "HIGH"
    if "Brute Force" in alert:
        return "MEDIUM"
    return "LOW"

@app.route("/")
def home():
    alerts_data = []
    if os.path.exists("../alerts/incidents.txt"):
        with open("../alerts/incidents.txt", "r") as f:
            for line in f.readlines():
                alerts_data.append({
                    "text": line.strip(),
                    "severity": get_severity(line)
                })
    return render_template("index.html", alerts=alerts_data)

if __name__ == "__main__":
    app.run(debug=True)