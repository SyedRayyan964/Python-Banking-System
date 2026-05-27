from File_Handler import File_Handling
class Bank:
    def __init__(self):
      self.FH=File_Handling()
        
    def Create_account(self,name=None,user_name=None,user_password=None,user_balance=None,physical_balance=None,date=None,time=None):
        try:
            if user_balance < 0:
                return {"Status": "Failed", "message": "Invalid initial money"}
            elif user_balance > physical_balance or physical_balance <= 0:
                return {"Status": "Failed", "message": "Insufficient funds"}
            elif user_name == '' or user_password == '' or name=='':
                return {"Status": "Failed", "message": "All fields are required"}
            else:
                physical_balance-=user_balance
            json_data=self.FH.load_user()
            for user in json_data["users"]:
                if user_name == user["user_name"] or name == user["name"] :
                 return {"Status": "Failed", "message": "This user name or name is already taken, Try again"}
            
            json_data["users"].append({
                "name": name,
                "user_name": user_name,
                "password": user_password,
                "balance": user_balance,
                "physical_balance": physical_balance,
                "date": date,
                "time": time,
            })
            return self.FH.save_user(json_data)
        except Exception as e:
             return {"Status": "Failed", "message": str(e)}
    def Login_account(self,user_name=None,name=None,user_password=None):
        json_data=self.FH.load_user()
        if user_name == '' or user_password == '' or name=='':
            return {"Status": "Failed","message": "The asked field's cannot be empty"}
        for user in json_data["users"]:
                if user_name == user["user_name"] and name == user["name"] and user_password == user["password"]:
                    return {"Status": "Success", "message": "Login successful", "balance": user["balance"], "physical_balance": user["physical_balance"]}
        return {"Status": "Failed", "message": "Invalid credentials, Try again"} 
    def Menu(self,user_input=None,user_name=None,name=None,user_password=None,deposit_money=None,withdraw_money=None):
       try:
        if user_input == 1:
            return self.Deposit(user_name,deposit_money)
        elif user_input == 2:
            return self.Withdraw(user_name,withdraw_money)
        elif user_input == 3:
            return self.Check_Balance(user_name)
        elif user_input == 4:
            return self.Transaction_History(user_name)
        elif user_input == 5:
                return {"Status": "System Shutdown", "message": "Thank you for using our services"}
        else:
            return {"Status": "Failed", "message": "Invalid input, Try again"}
       except Exception as e:
            return {"Status": "Failed", "message": str(e)}
    def Deposit(self,user_name=None,deposit_money=None):
        try:
            json_data=self.FH.load_user()
            check=False
            if deposit_money < 0:
                return {"Status": "Failed", "message": "Invalid deposit amount"}
            elif json_data["users"] == []:
                return {"Status": "Failed", "message": "No user has been found"}
            for user in json_data["users"]:
                if user_name == user["user_name"]:
                    check=True
                    if deposit_money > user["physical_balance"] or user["physical_balance"] <= 0:
                        return {"Status": "Failed", "message": "Insufficient funds"}
                    user["balance"] += deposit_money
                    user["physical_balance"] -= deposit_money
                    break
            if check is False:
               return {"Status":"Failed","message":"User not found"}
            result=self.FH.save_user(json_data)
            if result["Status"] == "Success":
                result=self.FH.Transiction_History_File_Handling( user_name=user_name, deposit=deposit_money, withdraw=None)
                return result
        except Exception as e:
            return {"Status": "Failed", "message": str(e)}
    def Withdraw(self,user_name=None,withdraw_money=None):        
        try:
            check=False
            json_data=self.FH.load_user()
            if withdraw_money < 0 or isinstance(withdraw_money, int) == False:
                return {"Status": "Failed", "message": "Invalid withdrawal amount"}
            else:
                for user in json_data["users"]:
                    if user_name == user["user_name"]:
                        check=True
                        if withdraw_money > user["balance"] or user["balance"] <= 0:
                            return {"Status": "Failed", "message": "Insufficient funds"}
                        user["balance"] -= withdraw_money
                        user["physical_balance"] += withdraw_money
                        break
                if check is False:
                    return {"Status":"Failed","message":"User not found"}
                result=self.FH.save_user(json_data)
                if result["Status"] == "Success":
                    result=self.FH.Transiction_History_File_Handling( user_name=user_name, deposit=None, withdraw=withdraw_money)
                    return result
        except Exception as e:    
            return {"Status": "Failed", "message": str(e)}
    def Check_Balance(self,user_name):        
        try:
            check=False
            json_data=self.FH.load_user()
            for user in json_data["users"]:
                if user_name == user["user_name"]:
                    check=True
                    return {"Status": "Success", "message": f"Your physical balance is [{user['physical_balance']}] and your account balance is [{user['balance']}]"}
            if check is False:
             return {"Status":"Failed","message":"User not found"}
        except Exception as e:
            return {"Status": "Failed", "message": str(e)}
    def Transaction_History(self,user_name=None):
        try:
          json_data=self.FH.show_user_transactions()
          fullis=[]
          if user_name not  in json_data:
             return {"Status": "Failed", "message": "No transactions found for this user, Try again"}
          for user in json_data[user_name]:
                fullis.append(user)
          if fullis == []:
             return {"Status": "Failed", "message": "No transactions found for this user, Try again"}
          return {"Status": "Success", "message": f"Your Transaction History:{fullis}"}
        except Exception as e:
             return {"Status": "Failed", "message": f"{e}"}
    

          

        

    