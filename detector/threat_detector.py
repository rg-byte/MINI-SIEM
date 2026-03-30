from rules.detection_rules import is_sqli, is_xss

failed_attempts = {}

def detect_threat(ip, request, status):
    alerts = []

    # Brute Force Detection
    if status == "401":
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
        if failed_attempts[ip] >= 3:
            alerts.append(f"Brute Force suspected from {ip}")

    # SQL Injection
    if is_sqli(request):
        alerts.append(f"SQL Injection attempt from {ip}")

    # XSS Attack
    if is_xss(request):
        alerts.append(f"XSS attack attempt from {ip}")

    return alerts