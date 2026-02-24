# import flask
from flask import *

# intialize the app 
app = Flask(__name__)

# define your route/ endpoint 
@app.route("/api/home")
# define your funtion
def home() :
    return "welcome home"

@app.route("/api/products")
# defeine products
def products():
    return "welcome to our products"


@app.route("/api/services")
# define services
def services() :
    return "welcome to our services"

@app.route("/api/contact")
def contact () :
    return "here are our contacts"

@app.route("/api/calc" , methods=["post"])
def calc() :
    num1 = request.form ["num1"]
    num2 = request.form["num2"]
    answer = int(num1) + int(num2) 
    return jsonify({"sum" : answer})




# run the app 
app.run(debug=True)