#Umang Ghoghari
#insta : @umang.66
# INstagram 2 : @thelatenightcoder


def contactbook():
    
    
    print("-----CONTACT BOOK APP----- UMANG GHOGHARI ")
    
    contacts = {}
    
    while(1):
        print("1: ADD CONTACT")
        print("2: REMOVE CONTACT")
        print("3: VIEW CONTACT")
        print("4: EXIT CONTACT BOOK ")
        
        operation = int(input("Enter Operation Which You Want to Perform > "))
        
        
        if(operation==1):
            
        
    
        
            
            contactnumb = input("Enter Contact Numb > ") #contact numb as a Key store Kri didhu Che dict ma
    
            personname = input("Enter Name > ")
            gmail = input("Enter Gmail > ")
            
            contacts[personname] = f"Number: {contactnumb}, Gmail: {gmail}"
                            
            print("Contact Added Successfully")
            
            
            
        elif(operation==2):
            for name in contacts:
                print(f"Here Is a List Of your Contacts")
                print("-", name) #dict mathi only name print krse
                
            
                
            contactremove = input("Enter Person name You Want To Remove Contact :")
            if(contactremove in contacts):
                del contacts[contactremove]
                print("Successfully DELETED ")
                print(f"After deleting contact : New List is {contacts}")
            else:
                print("Contact NOT FOUND")
                
        elif(operation == 3 ):
            print("Your Contacts name  in your List is : ")
            
            
            print("Your Contacts in your List Full Details is : ")
            print(contacts)
        
        elif(operation == 4):
            break
            print("You Are Exited")
        print("Thank You For Using UMANG GHOGHARI's Contact BOOK ")
            
            
        
            
contactbook()

            
        
