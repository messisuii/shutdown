def Shut_down():
    user= input("Do you want to shut down? ")
    if user.lower() == "yes":
        user = input("Are all your programs saved? ")
        if user.lower() == "yes":
            print("Shutting down")
        else:
            print("Save all programs before proceeding")
    elif user.lower() == "no":
        print("Abort shutting down")
    else:
        print("Please answer yes or no")
        
Shut_down()