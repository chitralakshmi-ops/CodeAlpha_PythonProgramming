def chatbot(user):
    if(user.lower()=="hello"):
        print("Hi!")
    elif(user.lower()=="how are you"):
        print("I'm Fine,Thanks!")
    elif(user.lower()=="bye"):
        print("GoodBye")
    else:
        print("Please say hello,how are you or bye")
while True:
    user=input("Ask something ")
    chatbot(user)
    if(user.lower()=="bye"):
        break