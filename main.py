from flask import Flask, render_template,request,redirect,url_for,session

from flask_pymongo import PyMongo
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

app.config["MONGO_URI"] = os.getenv("MONGODB_URI")

mongo = PyMongo(app)


@app.route ("/login", methods= ["POST", "GET"])
def login():
    if request.method == "POST":
        name = request.form["fullname"]
        user = request.form["name"]
        pswd = request.form ["p_word"]

        existing_user = mongo.db.signups.find_one({
            "fullname": name,
            "email": user,
            "password": pswd
        })
        # storing data for the reachedBottom function in the js file
        if existing_user:
            session["user"] = existing_user["fullname"]
            session["password"] = pswd
            return redirect(url_for("loading"))
        
        else:
            return redirect(url_for("index"))
    else:
        return render_template("login.html")

@app.route ("/loading")
def loading():
    return render_template("loading.html")


@app.route ("/")
def index():
    
    return render_template("index.html")

@app.route ("/feed")
def feed():
    # user = session.get("user")
    # return render_template ("feed.html", user = session["user"])
    return render_template("feed.html", user = session.get("user"))

@app.route ("/scammed")
def scammed():
    # variables to fetch user and password

    user = session.get("user")
    password = session.get("password")
    # check if user and password exists inside session
    if not user or not password:
        
        return redirect(url_for("login"))
        
    else:
        # everyone who signed up = everyone who fell for it
        victims = list(mongo.db.signups.find())
        return render_template("scammed.html",user = session["user"],
        password = session["password"], victims = victims )

@app.route("/signup", methods=["POST", "GET"])
def signup():
    if request.method == "POST":
        name = request.form["fullname"]
        email = request.form["email"]
        pswd = request.form["password"]
        
        # Create an account
        signup_data = {
            "fullname": name,
            "email": email,
            "password": pswd
        }
        mongo.db.signups.insert_one(signup_data)
        session["user"] = name
        session["password"] = pswd
        return redirect(url_for("loading"))
    else:
        return redirect(url_for("index"))

app.run(debug = True)