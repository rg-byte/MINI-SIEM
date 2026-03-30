def save_alert(alert):
    with open("alerts/incidents.txt", "a") as f:
        f.write(alert + "\n")