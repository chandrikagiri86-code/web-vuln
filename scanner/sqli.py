def scan_sqli(url, session):
    payloads = ["' OR '1'='1", "'--"]
    errors = ["sql syntax", "mysql", "database error"]

    for payload in payloads:
        res = session.get(url + "?id=" + payload)
        for error in errors:
            if error.lower() in res.text.lower():
                return True, payload
    return False, None
