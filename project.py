import os
from datetime import datetime

class Journal:

    
    def __init__(self):
        self.filename = "Journal.txt"

    def add(self):
        try:

            name = str(input("\nEnter Your Name : "))
            note = str(input("Write Your Journal : "))

            file = open(self.filename, "a")

            file.write("\n----------------------\n")
            file.write(f"User Name : {name}\n")
            file.write(f"Date : {datetime.now()}\n")
            file.write(f"Journal : {note}\n")

            file.close()

            print("\nJournal added successfully!")

        except Exception as e:
            print("\nError occurred : ", e)
               
    def view(self):
        try :
            if os.path.exists(self.filename):
                file = open(self.filename, "r")  
                content = file.read()  
            
                if content == "":
                    print("\nNo Entry Found ! Add New Entry First !")
                else:
                    print("\n------ All Entries ------")
                    print(content)
            
                file.close()
        
        except FileNotFoundError:
            print("\nNo File Found ! Plz Add New Entry First ! ")

    def search(self):
        try :
            word = input("\nEnter word to search : ")

            file = open(self.filename, "r")
            info = file.read()

            if word.lower() in info.lower():
                print("\nEntry Found :")
                print(info)

            file.close()
        except FileNotFoundError:
            print("\nNo journal file available !")

    def delete(self):
        try:
            if os.path.exists(self.filename):

                os.remove(self.filename)
                print("\nAll journal entries deleted!")

            else:
                print("\nNo journal file found!")

        except PermissionError:
            print("\nPermission denied! Cannot delete file.")


j = Journal()

print("\nWelcome to Personal Journal Manager")

while True:
    print("\nSelect an Option : ")
    print("1. Add New Entry")
    print("2. View all Entry")
    print("3. Search For an Entry")
    print("4. Delete An Entry")
    print("5. Exit")

    choice = int(input("\nEnter Your Choice : "))

    match choice : 
        case 1:
            j.add()
        case 2:
            j.view()
        case 3:
            j.search()
        case 4:
            j.delete()
        case 5:
            print("\nExiting......... Thank u !")
            break
        case _:
            print("\nInvalid Choice ! kindly Enter Valid Choice !")