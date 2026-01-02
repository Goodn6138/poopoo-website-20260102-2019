from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang=\"en\">
<head>
    <meta charset=\"utf-8\">
    <title>Poopoo Website</title>
</head>
<body>
    <h1>Welcome to the Poopoo website!</h1>
    <p>This is a simple placeholder page.</p>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
