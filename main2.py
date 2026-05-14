# from pathlib import Path
# def readfileandfolders():
#     p = Path('')
#     #rglob
#     items = list(p.rglob('*'))
#     for index , files in enumerate(items):
#         print(index+1,files)


# def create_file():
#     readfileandfolders()
#     file_name = input('Enter name of your file: ')
#     p = Path(file_name)
#     if p.exists():
#         print("FILE ALREADY EXISTS")
#     else:
#         with open(file_name,'w') as file:
#             content = input('Enter your content: ')
#             file.write(content)
#             print("CONTENT ADDED")



# def read_file():
#     readfileandfolders()
#     file_name = input('Enter name of your file: ')
#     p = Path(file_name)
#     if p.exists():
#         with open(file_name,'r') as file:
#             print(file.read())    
#     else:
#         print("FILE DOESNOT EXISTS")

# def update_file():
#     readfileandfolders()
#     file_name = input('Enter name of your file: ')
#     p = Path(file_name)
#     if p.exists():
#         print("Press 1 for overwriting")
#         print("Press 2 for append")

#         option = int(input("Enter your choice: "))

#         if option ==1:
#             with open(file_name,'w') as file:
#                 content = input('Enter your content: ')
#                 file.write(content)
            
#         elif option == 2:
#             with open(file_name,'a') as file:
#                 content = input('Enter your content: ')
#                 file.write(content)
        
#         else:
#             print("INVALID INPUT")

# import os
# def delete_file():
#     readfileandfolders()
#     file_name = input('Enter name of your file: ')
#     p = Path(file_name)
#     if p.exists():
#         os.remove(p)

    




# print("press 1 for creating a file")
# print("press 2 for reading a file")
# print("press 3 for updating a file")
# print("press 4 for deleting a file")
# print("press 0 for existing...")

# option = int(input("enter your choice:- "))

# if option == 1:
#     create_file()

# if option == 2:
#     read_file()

# if option == 3:
#     update_file()

