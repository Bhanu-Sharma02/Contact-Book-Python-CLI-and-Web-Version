print('-------Welcome to the contact book you can perform the below operation------ ')
print('1.Insert The contact')
print('2.Delete The contact')
print('3.Find The contact')
print('4.See the contatc book')
print('5. Exiting the contact book\n')
contact={}
def add_contact():
    name=input("Enter The Full Name :")
    phone=int(input("Enter The Phone number :"))
    name=name.capitalize()
    contact.update({name:phone})
    print(f"{name} and {phone}no  is saved in contact list!!")
def display():
    if(len(contact)==0):
        print('Contact list is empty!!\n')
        return 
    print(f"{contact}\n")
def delete():
    if len(contact)==0:
        print('contact list is empty!!!\n')
        return
    dname=input('Enter The contact name to delete :')
    dname=dname.capitalize()
    if dname not in contact:
        print("this contact is not persent in contact list!!!\n")
        return
    else:
        contact.pop(dname)
        print('Deleted contact Succesfully!!\n')
def find():
    if len(contact)==0:
        print('There is no contact in contact list!!!\n')
        return
    user=input("Enter the name of contact to find :")
    print() 
    user=user.capitalize()
    if user not in contact:
        print("This name of contact is not persent  in contact list!!\n")
        return
    else:
        print(f'The phone number of  {user} name is :{contact[user]}\n')
        print('succesfully find the contact\n')
while(True):
    print('1.for Insert/add The contatc press I')
    print('2. for Delete The contact press D')
    print('3. for Find The contact press F')
    print('4. for See the contatc list press S')
    print('5. for exiting the contact book press E')
    user=input("Enter your choice from the I,D,F,S and E:")
    user=user.lower()
    if user=='i':
        print("You want to  add the contact\n")
        add_contact()
    elif user=='d':
        print("You want to  delete the contact\n")
        delete()
    elif user=='f':
        print("You want to  find  the contact\n")
        find()
    elif user=='s':
        print('ypu want to see the contact list\n')
        display()
    elif user=='e':
        print('Good Bye! and thanks for using the program!!')
        break
    else:
        print("Invalid choice!!!\n")
        break
        