def scan_csrf(form):
    for input_tag in form.find_all("input"):
        name = input_tag.get("name", "")
        if "csrf" in name.lower():
            return False
    return True
