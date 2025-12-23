def scan_xss(url, form, session):
    payload = "<script>alert('XSS')</script>"
    data = {}

    for input_tag in form.find_all("input"):
        name = input_tag.get("name")
        if name:
            data[name] = payload

    action = form.get("action")
    target = url if action is None else url + action

    response = session.post(target, data=data)

    if payload in response.text:
        return True, payload
    return False, None
