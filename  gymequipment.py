# adding products through flask
# import flask
from flask import * 
import pymysql
import os

# initialize  the app 
app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/images"
# define route / endpoint
@app.route("/api/add_products" , methods=["POST"])

# define add_products
def add_product () :
    # getting product information from the form data
    name = request.form["name"]
    brand= request.form["brand"]
    category = request.form["category"]
    weight = request.form["weight"]
    price = request.form["price"]
    stock = request.form["stock"]
    photo = request.files["photo"]
    # getting file name
    filename = photo.filename
    # show where images will be saved
    photopath = os.path.join(app.config["UPLOAD_FOLDER"] , filename)
    # save photo
    photo.save(photopath)

    # connection to database
    connection = pymysql.connect(user = "root" , host = "localhost" , password = "" ,database = "kifarusokogarden")

    # define cursor
    cursor = connection.cursor()

    # define sql querry
    sql = "insert into gymequpiment(name,brand,category,weight,price,stock,photo)values(%s,%s,%s,%s,%s,%s,%s)"

    # define data
    data = (name , brand ,category , weight , price , stock ,filename)

    # run querry
    cursor.execute(sql , data)

    # save changes
    connection.commit()

    # return resonse
    return jsonify ({"message" : "product added successful"})

















# run the app 
app.run(debug=True)