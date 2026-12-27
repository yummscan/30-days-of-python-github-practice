import pymongo
import os
from dotenv import load_dotenv
load_dotenv()
uri = os.getenv('MONGODB_URI')
client = pymongo.MongoClient(uri)
db = client['thirty_days_of_python']
#db.students.insert_many([{"name": "Jeff", "country": "Georgia", "age": 12}, {"name": "Dmitri", "country": "Russia", "age": 20}, {"name": "Albert", "country": "Macedonia", "age": 67}])
#db.students.delete_one({"name": "Jeff"})
#db.students.delete_one({"name": "Dmitri"})
#db.students.delete_one({"name": "Albert"})
for student in db.students.find():
    if "age" in student:
        print(f'{student["name"]}: {student["age"]}')
    else:
        print(f'{student["name"]}: no age')
