import json
import string
import random
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

FILE = "data.json"

# Load data
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Generate short code
def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None

    if request.method == "POST":
        long_url = request.form["url"]
        data = load_data()

        code = generate_code()

        data[code] = {
            "url": long_url,
            "clicks": 0
        }

        save_data(data)
        short_url = request.host_url + code

    return render_template("index.html", short_url=short_url)

@app.route("/<code>")
def redirect_url(code):
    data = load_data()

    if code in data:
        data[code]["clicks"] += 1
        save_data(data)
        return redirect(data[code]["url"])
    
    return "❌ Invalid URL"

if __name__ == "__main__":
    app.run(debug=True)