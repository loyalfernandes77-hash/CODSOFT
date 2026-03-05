from tkinter import *


def add_value(contact_list):
        name=input("Enter name of Contact: ")
        number=int(input("Enter phone number: "))
        email=input("ENter email: ")
        address=input("Enter Address: ")
        contact_list[name]={"Phone":number,"Email":email,"Address":address}
        print(contact_list)

def display_contacts(contact_list):
      window=Tk()
      window.title("Contact List")
      window.geometry("400x400")
      window.config(bg="#5cfcff")

      if not contact_list:
            Label(window, text="No contacts to display! ",
            bg= "#5cfcff",font=("Arial",30)).pack(pady=20)
      else:
            output=""
            for name,details in contact_list.items():
                  output+=f"name:{name}\n"
                  output+=f"Phone:{details['Phone']}\n"
                  output+=f"Email:{details['Email']}\n"
                  output+=f"Address:{details['Address']}\n"
                  output+="\n"
                  #print("="*30)

            Label(window,text=output,
                  bg="#5cfcff",justify=LEFT).pack(padx=10,pady=10)
      window.mainloop()

def update_contact(contact_list,to_upd):
       for name,details in contact_list.items():
                        if name.strip().lower()==to_upd.strip().lower():
                            name=input("Enter name to update: ")
                            number=int(input("Enter phone number to update: "))
                            email=input("ENter email to update : ")
                            address=input("Enter Address to update: ")
                            contact_list[name]={"Phone":number,"Email":email,"Address":address}   
                            print("\n Contact Updated Successfully! \n")
                        else:
                               print("\n Contact not found, enter a valid name! \n")

       return contact_list


def delete_contact(contact_list,to_delete):
       for name,details in list(contact_list.items()):
              if name.strip().lower()==to_delete.strip().lower():
                     del contact_list[name]
                     print("Contact Deleted Successfuly! ")             
                     break
       return contact_list

def search_value_Name(to_search,contact_list):
                 found= False
                 window=Tk()
                 window.title("Contact List")
                 window.geometry("400x400")
                 window.config(bg="#5cfcff")

                 for name,details in contact_list.items():
                        if name.strip().lower()==to_search.strip().lower():
                               output=""
                               output+=f"name:{name}\n"
                               output+=f"Phone:{details['Phone']}\n"
                               output+=f"Email:{details['Email']}\n" 
                               output+=f"Address:{details['Address']}\n"
                               found= True
                               break
                        elif str(to_search)==str(details['Phone']):
                               output=""
                               output+=f"name:{name}\n"
                               output+=f"Phone:{details['Phone']}\n"
                               output+=f"Email:{details['Email']}\n"
                               output+=f"Address:{details['Address']}\n"
                               found= True
                               
                               break
                 Label(window,text=output,
                  bg="#5cfcff",justify=LEFT).pack(padx=10,pady=10)
                 window.mainloop()
                                                     
                               
                        
                 

def ask():
     contact_list={}
     
     while True:
          cho=int(input("1. If you want to add a contact type:'1'\n" \
          "If you are done with contacts type '2'\n "
          "If you want to Search with name type 3: \n"
          "If you want to see the stored type 4:"
          "If you want to update contact type 5:"
          "If you want to Delete contact, press 6:"))
      

          if cho == 1:
               add_value(contact_list)

          elif cho == 2:
               print("Program finish.")
               break
          elif cho == 3:
                 search_input=input("Enter the name: ")
                 search_value_Name(search_input,contact_list)

          elif  cho==4:
                 display_contacts(contact_list)

          elif cho==5:
                 update_to=input("enter the name to update: ")
                 contact_list=update_contact(contact_list,update_to)
                 
          elif cho==6:
                 to_delete=input("Enter contact name to be deleted:")
                 contact_list=delete_contact(contact_list,to_delete)
                 
          else:
               print("Invlaid Output.")
     print("Contact List:\n")
     display_contacts(contact_list)
     #for name,details in contact_list.items():
      #     print(f"Name:{name}")
       #    print(f"Phone:{details['Phone']}")
        #   print(f"Email:{details['Email']}")
         #  print(f"Address:{details['Address']}")
     print(contact_list)

ask()