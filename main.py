from pathlib import Path
import os
def readfileandfolder():
    path = Path('')
    items=list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")


def createfile():
    try:
        readfileandfolder()
        name = input("please tell your file name :- ")
        p =Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("wha you want to write in file ? :- ")
                fs.write(data)
            
            print(F"FILE CREATED SUCCESFULLY")
        else:
            print("this file already exist" ) 

    except Exception as err:
        print(f"an error occures as {err}")

def readfile():
    try:
        readfileandfolder()
        name = input("please tell your file name to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, "r") as fs:
                data = fs.read()
                print(data)

            print("file read successfully")
        else:
            print("this file does not exist")
    except Exception as err:
        print(f"an error occurred as {err}")

def updatefile():
    try:
        readfileandfolder()
        name = input("which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of file")
            print("press 2 for updating the content of file")
            print("press 3 for appending the content of file")

            res= int(input("please tell your choice :- "))
            
            if res == 1:
                newname = input("please tell your new file name :- ")
                p.rename(newname)
                print("file renamed successfully")

            elif res == 2:
                data = input("what you want to update in file ? :- ")
                with open(p, "w") as fs:
                    fs.write(data)
                print("file updated successfully")

            elif res == 3:
                data = input("what you want to append in file ? :- ")
                with open(p, "a") as fs:
                    fs.write(data)
                print("file appended successfully")

            else:
                print("invalid choice")
    except Exception as err:
        print(f"an error occurred as {err}")

def deletefile():
    try:
        readfileandfolder()
        name = input("which file you want to delete :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("file deleted successfully")
        else:
            print("this file does not exist")
    except Exception as err:
        print(f"an error occurred as {err}")

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion a file")

check = int(input("please tell your number :- "))

if check==1:
    createfile()

if check==2:
    readfile()

if check==3:
    updatefile()

if check==4:
    deletefile()