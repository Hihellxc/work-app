
from pymongo.mongo_client import MongoClient

uri = "mongodb+srv://nampratai:Iamthenolee07@cluster0.xd3wfgn.mongodb.net/"

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
    db = client["students"]
    collection = db["std_info"]
    while True:
        print("===MENU===")
        print("1: show all records")
        print("2: insert record")
        print("3: update record")
        print("4: delete record")
        print("5: exit")
        choice = input("Please choose:")
        choice = int(choice)
        if choice==1:
            print(f'found {collection.count_documents({})} records')
            all_students = collection.find()
            for std in all_students:
                print(std)
        elif choice==2:
            id=input("Input student id:")
            name=input("Input fullname:")
            major=input("Input major:")
            gpa=input("Input gpa:")
            gpa=float(gpa)
            try:
                collection.insert_one({"_id":id,
                                    "fullname":name,
                                    "major":major,
                                    "gpa":gpa
                                    })
            except Exception as e:
                print(e)
        elif choice==3:
            id = input("Enter students id to update: ")

            student = collection.find_one({"_id": id})
            if not student:
                print("Student not found")
            else:
                print("Current data: ", student)

                name = input("New fullnamr: ")
                major= input("New major: ")
                gpa = input("New gpa: ")

                update_data = {}
                if name:
                    update_data["fullname"] = name
                if major:
                    update_data["major"] = major
                if gpa:
                    update_data["gpa"] = gpa

                if update_data:
                    result = collection.update_one(
                        {"_id": id},
                        {"$set": update_data}
                    )
                    print(f"Updated {result.modified_count} record")
                else:
                    print("No data to update")

        elif choice==4:
            id = input("Enter student id to delete: ")
            result = collection.delete_one({"_id": id})
            if result.deleted_count == 1:
                print("Delete success")
            else:
                print("Student not found")

        elif choice==5:
            break

        else:
            print("Invaid choice")
            break

except Exception as e:
    print(e)
finally:
    client.close()