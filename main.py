from parser.log_parser import parse_log
from detector.threat_detector import detect_threat
from alerts.alert_manager import save_alert

with open("logs/sample_logs.txt", "r") as logs:
    for line in logs:
        ip, request, status = parse_log(line)
        alerts = detect_threat(ip, request, status)
        for alert in alerts:
            print(alert)
            save_alert(alert)