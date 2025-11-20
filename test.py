from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get("name", "")
    # ❌ Vulnerable: user input is rendered directly into HTML
    return f"<h1>Hello {name}</h1>"

if __name__ == "__main__":
    app.run(debug=True)
