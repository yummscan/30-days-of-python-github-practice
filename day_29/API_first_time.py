import pymongo
import os
from dotenv import load_dotenv
from flask import Flask, request
app = Flask(__name__)
load_dotenv()
uri = os.getenv('MONGODB_URI')
client = pymongo.MongoClient(uri)
db = client['thirty_days_of_python']
@app.route('/')
def home():
    return 'Hello!'

@app.route('/students')
def _students():
    result = []
    for student in db.students.find():
        result.append({"name": student["name"], "country": student.get("country", "no country"), "age": student.get("age", "no age")})        
    return result

@app.route('/students', methods=['POST'])
def add_students():
    student = request.json
    db.students.insert_one(student)
    return {"message": "student added"}

@app.route('/students/<name>')
def single_student(name):
    return name

@app.route('/students/<name>', methods=['PUT'])
def update(name):
    change = request.json
    db.students.update_one({"name": name}, {"$set": change})
    return {'message':'student updated'}

@app.route('/students/<name>', methods=['DELETE'])
def delete(name):
    db.students.delete_one({"name": name})
    return {'message':'student deleted'}

if __name__ == '__main__':
    app.run(debug=True, port=5001)