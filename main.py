from Input_Handler import input_handler
Flows = input_handler()

if __name__=="__main__":
    while True:
        print("Welcome to the CLI Banking System!")
        print("Please select an option:")
        print("1. Create Account")
        print("2. login")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == '1':
            physical_balance=int(input("Enter the physical balance to verify you are able to use the system: "))
            result = Flows.create_account_flow(physical_balance)
        elif choice == '2':
            result=Flows.login_flow()
        elif choice == '3':
            print("Thank you for using the CLI Banking System. Goodbye!")
            break

    
    
    
    