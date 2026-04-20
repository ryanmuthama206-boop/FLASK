# import flask 
from flask import * 
import pymysql
import os
from flask_cors import CORS
# initialize the app 
app = Flask(__name__)
CORS(app) 

app.config["UPLOAD_FOLDER"] = "static/images"

# define your route/endpoint
@app.route("/api/signup" , methods = ["POST"])
# define function to signup 
def signup():
    # get user inputs from the form data 
    username = request.form[ "username"]
    email = request.form [ "email"]
    password = request.form["password"]
    phone = request.form ["phone"]

    # establish connnection to database
    connection = pymysql.connect(user="ryankifaru" ,host=" mysql-ryankifaru.alwaysdata.net" , password="modcom2026" , 
                                 database="ryankifaru_sokogarden")
    # define your cursor 
    cursor= connection.cursor()

    # define sql  to insert
    sql = "insert into users (username , email , password , phone) values(%s , %s ,%s ,%s)"
    # define your data
    data = (username , email , password , phone)

    # execute/run query
    cursor.execute(sql , data )

    # commite/save changes
    connection.commit()
    #  return respponse to the user 
    return jsonify({"message" : "signup successful"})
# sign in / login 
# define your rout / end  point
@app.route("/api/signin" , methods = ["post"])
#  define sign in 
def signin () :
    # get user information from the form data
    email = request.form["email"]
    password = request.form["password"]

    # connect to database
    connection = pymysql.Connection(user="ryankifaru" , host = " mysql-ryankifaru.alwaysdata.net" ,
     password = "modcom2026" , database = "ryankifaru_sokogarden")
    #   define cursor
    cursor = connection . cursor (pymysql.cursors.DictCursor)
    #  define sql to select
    sql = "select * from users where email = %s and password = %s"

    # define data
    data =(email , password)
     
    #  run query
    cursor . execute(sql , data)

    # check if user exists 
    if cursor.rowcount==0 :
        return jsonify({"message" : "login failed"})
    else :
            # fetch user
            user = cursor.fetchone()
            return jsonify({"message" : "login successful" , "user" : user})

# add product
# define your rout/endpoint
@app.route("/api/add_product" , methods = ["post"])
# define routehtts
def add_products() :
    # get product information from the form data
    product_name = request.form["product_name"]
    product_description = request.form["product_description"]
    product_cost = request.form["product_cost"]
    product_photo = request.files["product_photo"]

    # geting file name 
    filename = product_photo.filename

    # show where images will be saved 
    photopath = os.path.join(app.config["UPLOAD_FOLDER"] , filename)
    # save the photo 
    product_photo.save(photopath)

    # connect to database
    connection = pymysql.connect(user="ryankifaru" , host = " mysql-ryankifaru.alwaysdata.net" , database = "ryankifaru_sokogarden"
    , password = "modcom2026") 

    # define cursor
    cursor = connection.cursor()
     
    #  define your sql to insert
    sql="insert into product_details (product_name , product_description , product_cost , product_photo) values(%s , %s , %s , %s)"

    # define data 
    data = (product_name , product_description , product_cost ,filename)

    # run sql
    cursor.execute(sql , data)

    # save changes
    connection.commit()

    # return response
    return jsonify ({"message" : "added product successful"})


#fetch/get products
# define route/ endpoint
@app.route("/api/getproducts") 
# define your functions
def getproducts ():
    # connection to database
    connection = pymysql.connect(host=" mysql-ryankifaru.alwaysdata.net" , user="ryankifaru" , password="modcom2026" , database="")
    # define cursor 
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # define sql to select
    sql = "Select * from product_details"
    # execute /run query
    cursor.execute(sql)
    #fecth all the products
    allproducts = cursor.fetchall()

    # return all the products 
    return jsonify (allproducts)






# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth
 
@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"
 
        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))
 
        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']
 
        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')
 
        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount
            ,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }
 
        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }
 
        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL
 
        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})

