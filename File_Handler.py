import json
import datetime
class File_Handling:
 def load_user(self):
        try:
            with open("Data_Register.json", "r") as file:
                json_data = json.load(file)
                return json_data
        except (json.JSONDecodeError, FileNotFoundError):
            json_data = {"users": []}
            with open("Data_Register.json", "w") as file:
                json.dump(json_data, file, indent=4)
                return {"users": []}
 def save_user(self,json_data):
        with open("Data_Register.json", "w") as file:
            json.dump(json_data, file, indent=4)
            return {"Status": "Success", "message": "Operation Done"}
 def show_user_transactions(self):
     try:
            with open("Transaction_History.json", "r") as file:
                json_data = json.load(file)
                return json_data
     except (json.JSONDecodeError, FileNotFoundError):
            json_data = {"users": []}
            with open("Data_Register.json", "w") as file:
                json.dump(json_data, file, indent=4)
                return {"users": []}
 def Transiction_History_File_Handling(self, user_name=None, deposit=None, withdraw=None):
     try:
        with open("Data_Register.json", "r") as file:
            json_data = json.load(file)

        # Load existing transactions
        try:
            with open("Transaction_History.json", "r") as file:
                data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}
            return {"Status": "Failed","message":"No data found"}

        for user in json_data["users"]:
            if user_name == user["user_name"]:

                if user_name not in data:
                    data[user["user_name"]] = []

                if deposit is not None:
                    data[user["user_name"]].append({
                        "user": user_name,
                        "deposit": deposit,
                        "withdraw": None,
                        "date": str(datetime.date.today()),
                        "time": datetime.datetime.now().strftime("%H:%M:%S")
                    })

                elif withdraw is not None:
                    data[user["user_name"]].append({
                        "user": user_name,
                        "deposit": None,
                        "withdraw": withdraw,
                        "date": str(datetime.date.today()),
                        "time": datetime.datetime.now().strftime("%H:%M:%S")
                    })

                with open("Transaction_History.json", "w") as file:
                    json.dump(data, file, indent=4)
                return {"Status":"Success","message":"Money diposit or withdraw has been done"}
        return {"Status":"Failed","message":"Our team is working on it"}

     except Exception as e:
        return {"Status": "Failed", "message": str(e)}