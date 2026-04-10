#Contact Base Management System :-
'''
#1. Add Contact
        #Display - Name,Mobile,Mail
#2. Update Contact
        #Display - Old Mobile Num To New Mobile Num
#3. List of Contacts
        #Display - List of Contacts
#4. Delete Contact
        #Deleting Contacts
#5. Exit
        #Exiting.........!!!!!
'''

class Contact:
    def __init__(self,name,mobile,mail): #Represents a single contact
        self.name=name                   #Contact's name
        self.mobile=mobile               #Mobile number
        self.mail=mail                   #Mail id
    def display(self):                   #readable format like: Name:Simha, Mobile:86245754, Mail:simha@mail.com
        print("Name:{},Mobile:{},Mail:{}".format(self.name,self.mobile,self.mail))
class ContactManager:                    #Handles all operations
    def __init__(self):                  #Initializing an empty list
        self.contacts=[]                 
    def add_contact(self):               #Adding new contact as inputs
        name=input("Enter your name:")
        mobile=int(input("Enter your mobile no:"))
        mail=input("Enter your mail:")
        contact=Contact(name,mobile,mail)
        self.contacts.append(contact)    #Storing in self.contacts list
        print("Contact Added successfully\n")
    def display_contacts(self):          #If the list is empty, it prints "No Contacts" Found"
        if not self.contacts:            
            print("No contacts found\n")
            return                       #Prints contacts list
        print("\nContact List:")         
        i=1
        for contact in self.contacts:
            print(str(i)+".",end="")
            contact.display()
            i+=1
        print()
    def update_contact(self):
        self.display_contacts()
        if not self.contacts:
            return
        ind=int(input("Enter contact number to update:"))-1
        if ind>=0 and ind<len(self.contacts):
            print("Enter new details:")
            new_mobile=input("New Mobile no:")
            new_mail=input("New Mail:")
            self.contacts[ind].mobile=new_mobile
            self.contacts[ind].mail=new_mail
            print("Contact Updated Successfully!\n")
        else:
            print("Invalid Conact Number\n")
    def delete_contact(self):
        self.display_contacts()
        if not self.contacts:
            return
        ind=int(input("Enter contact number to delete:"))-1
        if ind>=0 and ind<len(self.contacts):
            self.contacts.pop(ind)
            print("Contact deleted Successfully\n")
            return
        print("Invalid contact number\n")
def main():
    manager=ContactManager()
    while True:
        print("===== Contact Management System =====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Display Contacts")
        print("4. Delete Contact")
        print("5. Exit")
        choice=input("Enter your choice:")
        if choice=='1':
            manager.add_contact()
        elif choice=='2':
            manager.update_contact()
        elif choice=='3':
            manager.display_contacts()
        elif choice=='4':
            manager.delete_contact()
        elif choice=='5':
            print("Exiting...")
        else:
            print("Invalid Choice\n")
if __name__=="__main__":
    main()

