from flask import Flask, render_template, request
import requests
from scanner.crawler import crawl, get_forms
from scanner.xss import scan_xss
from scanner.sqli import scan_sqli
from scanner.csrf import scan_csrf

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    if request.method == "POST":
        target = request.form["url"]
        session = requests.Session()

        links = crawl(target)

        for link in links:
            forms = get_forms(link)

            for form in forms:
                xss, payload = scan_xss(link, form, session)
                if xss:
                    results.append(("XSS", link, "High", payload))

                if scan_csrf(form):
                    results.append(("CSRF", link, "Medium", "No CSRF Token"))

            sqli, payload = scan_sqli(link, session)
            if sqli:
                results.append(("SQLi", link, "Critical", payload))

    return render_template("index.html", results=results)

app.run(debug=True)
