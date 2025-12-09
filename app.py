from flask import Flask, jsonify, render_template, request, redirect
from pymongo import MongoClient
import json
import os

app = Flask(__name__)

# ---------- PART 1: JSON API FROM FILE ----------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

@app.route('/api')
def api():
    with open(DATA_FILE, 'r') as file:
        data = json.load(file)
    return jsonify(data)

# ---------- PART 2: MONGODB + FORM ----------

MONGO_URI = "mongodb+srv://rvsnanirudh72_db_user:nhe2mEFhuOZ7Pk7e@cluster0.dkhayrm.mongodb.net/?appName=Cluste0"



client = MongoClient(MONGO_URI)
db = client["flaskdb"]        # database name
collection = db["users"]      # collection name


@app.route('/')
def form():
    return render_template('form.html', error=None)


@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form['name']
        email = request.form['email']

        collection.insert_one({
            "name": name,
            "email": email
        })

        return redirect('/success')

    except Exception as e:
        return render_template('form.html', error=str(e))


@app.route('/success')
def success():
    return "Data submitted successfully"


# ---------- MAIN ----------

if __name__ == "__main__":
    app.run(debug=True)
