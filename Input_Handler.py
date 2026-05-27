from  CLI_Banking_System import Bank
import datetime
class input_handler:
    def __init__(self):
        self.Bank = Bank()
    def create_account_flow(self,physical_balance):
          try:
            self.name = input("Enter your name: ")
            self.User_name = input("Enter the username you want for this account: ")
            self.User_password = input("Enter a password for your account: ")
            self.User_Money = float(input("Enter the initial deposit amount: "))
            self.User_balance = physical_balance
            self.Date = str(datetime.date.today())
            self.Time = datetime.datetime.now().strftime("%H:%M:%S")
            self.result = self.Bank.Create_account(
                self.name,
                self.User_name,
                self.User_password,
                self.User_Money,
                self.User_balance,
                self.Date,
                self.Time
            )
            if self.result["Status"] == "Success":
              print(self.result)
              return self.Menu_flow(self.User_name,self.name,self.User_password)
            print(self.result)
          except Exception as e:
             print({"Status": "Failed", "message": str(e)})
    def login_flow(self):
       try:
        self.name=input("Enter your name: ")
        self.user_name= input("Enter your user_name: ")
        self.user_password=input("Enter your password: ")
        self.result=self.Bank.Login_account(user_name=self.user_name,name=self.name,user_password=self.user_password)
        if self.result["Status"]== "Success":
           print(self.result)
           self.result= self.Menu_flow(user_name=self.user_name,name=self.name,user_password=self.user_password)
        print(self.result)
        return
       except Exception as e:
          return ({"Status": "Failed", "message": str(e)})
    def Menu_flow(self,user_name=None,name=None,user_password=None):
        while True: 
            self.withdraw_money=None
            self.deposit_money=None
            print("Welcome to the menu!")
            print("Please select an option:")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Transaction History")
            print("5. Exit")
            user_input = int(input("Enter your choice (1/2/3/4/5): "))
            if user_input == 1:
               self.deposit_money=int(input("Enter how much money you want to depsit: "))
            elif user_input == 2:
               self.withdraw_money=int(input("Enter how much money you want to withdraw: "))
            if isinstance(user_input, int) and 1 <= user_input <= 5:
                self.result=self.Bank.Menu(user_input,user_name,name,user_password,self.deposit_money,self.withdraw_money)
                if self.result["Status"] == "Success":
                  print(self.result)
                  continue
                elif self.result["Status"] == "System Shutdown":
                    return self.result
                elif self.result["Status"] == "Failed":
                   print(self.result)
            return {"Status": "Failed","message":"Invalid input!"}