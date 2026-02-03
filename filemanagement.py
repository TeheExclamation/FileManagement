import os

while True:
    print("1. Make a file \n2. Delete a file \n3. Rename a file \n4. Exit \n\n")
    choice = input(">> ")

    if choice == "1":

        filename = input("Insert file name > ")
        try:
            with open(filename, "w") as file:

                file.write(input("Insert content >"))
                print("File with contents made! \n\n")
        except:
            print("Error in creating, please make sure there isnt another file with that name. \n\n")

    elif choice == "2":
        delete = input("Insert file name > ")
        if delete != "filemanagement.py":
            try:
                os.remove(delete)
            except:
                print("Error in deleting, please make sure that the file exists. \n\n")
        else:
            print("Why try and do that? ._.")
    
    elif choice == "3":
        oldname = input("Old name > ")
        newname = input("New name > ")
        try:
            os.rename(oldname,newname)
        except:
            print("File you are trying to rename doesnt exist.")


    elif choice == "4":
        print("Exiting.")
        break

    else:
        print("Invalid choice. \n\n")