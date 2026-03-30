def parse_log(line):
    parts = line.split(" ")
    ip = parts[0]
    request = " ".join(parts[5:8])
    status = parts[-1]
    return ip, request, status