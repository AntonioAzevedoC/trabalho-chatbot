# flask run --debug
from flask import Flask, render_template, request
from markupsafe import escape

# Iniciating flask program
app = Flask(__name__)

# What will be returned in the main route
@app.route('/')
def rootRoute():
    # return "<h1>Hello world!</h1>"
    return render_template("index.html") # Rendering index HTML page

@app.route("/hello")
def hello():
    return f"<h1>Hello Anderson!</h1>" # Hello Anderson!

# Redirecting with parameters
@app.route("/hello/<username>")
def helloUser(username):
    return f"<p>Hello {escape(username)}!</p>"
