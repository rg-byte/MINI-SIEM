import re

SQLI_PATTERN = r"(\%27)|(\')|(\-\-)|(\%23)|(#)"
XSS_PATTERN = r"<script.*?>.*?</script.*?>"

def is_sqli(payload):
    return re.search(SQLI_PATTERN, payload, re.IGNORECASE)

def is_xss(payload):
    return re.search(XSS_PATTERN, payload, re.IGNORECASE)