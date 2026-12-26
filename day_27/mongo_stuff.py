from dotenv import load_dotenv
import pymongo
import os # importing operating system module
load_dotenv()
uri = os.getenv('MONGODB_URI')
client = pymongo.MongoClient(uri)
db = client["thirty_days_of_python"]
#db.students.insert_many([{"name": "Pat", "country": "China", "age": 47}, {"name": "Chad", "country": "Chad", "age": 17}, {"name": "Maggie", "country": "Britain", "age": 31}])
#db.students.insert_one({"name": "Asha", "country": "India", "age": 22})
print(client.list_database_names())
#db.students.delete_many({"country":"China"})
#db.students.delete_one({"country":"Britain"})
#db.students.delete_one({"country":"Chad"})
#db.students.delete_one({"age":17})
#db.students.delete_one({"age":31})
#db.students.insert_one({"name": "Pat", "country": "China", "age": 47})
#db.students.insert_many([{"name": "Maggie"},{"name":"Chad"}])
#db.students.update_one({"name": "Asha"}, {"$set":{"country":"Pakistan"}})
for student in db.students.find():
    print(student)
