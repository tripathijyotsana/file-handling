from tkinter import *
from tkinter import messagebox
from pathlib import Path
import os
import shutil


root = Tk()
root.title("File Management System")
root.geometry("500x500")


# ---------------- FUNCTIONS ----------------

def create_file():
    file_name = entry1.get()
    content = text_area.get("1.0", END)

    p = Path(file_name)

    if p.exists():
        messagebox.showerror("Error", "File already exists!")

    else:
        with open(file_name, "w") as file:
            file.write(content)

        messagebox.showinfo("Success", "File created successfully!")


def read_file():
    file_name = entry1.get()

    p = Path(file_name)

    if p.exists():

        with open(file_name, "r") as file:
            content = file.read()

        text_area.delete("1.0", END)
        text_area.insert(END, content)

    else:
        messagebox.showerror("Error", "File not found!")


def update_file():
    file_name = entry1.get()

    p = Path(file_name)

    if p.exists():

        content = text_area.get("1.0", END)

        with open(file_name, "w") as file:
            file.write(content)

        messagebox.showinfo("Success", "File updated!")

    else:
        messagebox.showerror("Error", "File not found!")


def delete_file():
    file_name = entry1.get()

    p = Path(file_name)

    if p.exists():

        os.remove(file_name)

        messagebox.showinfo("Success", "File deleted!")

    else:
        messagebox.showerror("Error", "File not found!")


def rename_file():
    old_name = entry1.get()
    new_name = entry2.get()

    p = Path(old_name)

    if p.exists():

        p.rename(new_name)

        messagebox.showinfo("Success", "File renamed!")

    else:
        messagebox.showerror("Error", "File not found!")


def create_folder():
    folder_name = entry1.get()

    p = Path(folder_name)

    if p.exists():

        messagebox.showerror("Error", "Folder already exists!")

    else:

        p.mkdir()

        messagebox.showinfo("Success", "Folder created!")


def delete_folder():
    folder_name = entry1.get()

    p = Path(folder_name)

    if p.exists():

        shutil.rmtree(folder_name)

        messagebox.showinfo("Success", "Folder deleted!")

    else:
        messagebox.showerror("Error", "Folder not found!")


# ---------------- UI ----------------

Label(root, text="File/Folder Name").pack(pady=5)

entry1 = Entry(root, width=50)
entry1.pack(pady=5)

Label(root, text="New File Name (Rename)").pack(pady=5)

entry2 = Entry(root, width=50)
entry2.pack(pady=5)

Label(root, text="Content").pack(pady=5)

text_area = Text(root, height=10, width=50)
text_area.pack(pady=10)


Button(root, text="Create File", width=20, command=create_file).pack(pady=5)

Button(root, text="Read File", width=20, command=read_file).pack(pady=5)

Button(root, text="Update File", width=20, command=update_file).pack(pady=5)

Button(root, text="Delete File", width=20, command=delete_file).pack(pady=5)

Button(root, text="Rename File", width=20, command=rename_file).pack(pady=5)

Button(root, text="Create Folder", width=20, command=create_folder).pack(pady=5)

Button(root, text="Delete Folder", width=20, command=delete_folder).pack(pady=5)


root.mainloop()
