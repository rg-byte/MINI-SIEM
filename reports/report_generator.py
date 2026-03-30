def generate_report():
    with open("alerts/incidents.txt", "r") as f:
        data = f.read()

    with open("reports/final_report.txt", "w") as r:
        r.write("=== Security Incident Report ===\n\n")
        r.write(data)