import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=8000)
client.admin.command("ping")
print("Connected to MongoDB!")

students = client["school"]["students"]

# Create
result = students.insert_one({"name": "Ravi", "age": 25, "city": "Chennai"})
print("Inserted id:", result.inserted_id)

# Read test
for s in students.find():
    print(s)

# Update
students.update_one({"name": "Ravi"}, {"$set": {"age": 26}})

# Delete (uncomment after you've seen the data in Atlas)
# students.delete_one({"name": "Ravi"})