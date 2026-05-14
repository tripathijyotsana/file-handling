import streamlit as st
from pathlib import Path
import os
import shutil


st.set_page_config(page_title="File Manager", layout="centered")

st.title("📁 File Management System")


# ---------------- CREATE FILE ----------------

def create_file(file_name, content):
    p = Path(file_name)

    if p.exists():
        return "File already exists!"

    with open(file_name, "w") as file:
        file.write(content)

    return "File created successfully!"


# ---------------- READ FILE ----------------

def read_file(file_name):
    p = Path(file_name)

    if p.exists() and p.is_file():

        with open(file_name, "r") as file:
            return file.read()

    return "File not found!"


# ---------------- UPDATE FILE ----------------

def update_file(file_name, content, mode):
    p = Path(file_name)

    if p.exists():

        if mode == "Overwrite":
            with open(file_name, "w") as file:
                file.write(content)

        elif mode == "Append":
            with open(file_name, "a") as file:
                file.write(content)

        return "File updated successfully!"

    return "File not found!" 


# ---------------- DELETE FILE ----------------

def delete_file(file_name): 
    p = Path(file_name)

    if p.exists() and p.is_file():
        os.remove(file_name)
        return "File deleted successfully!"

    return "File not found!"


# ---------------- RENAME FILE ----------------

def rename_file(old_name, new_name):
    p = Path(old_name)

    if p.exists():
        p.rename(new_name)
        return "File renamed successfully!"

    return "File not found!"


# ---------------- CREATE FOLDER ----------------

def create_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        return "Folder already exists!"

    p.mkdir()

    return "Folder created successfully!"


# ---------------- DELETE FOLDER ----------------

def delete_folder(folder_name):
    p = Path(folder_name)

    if p.exists() and p.is_dir():
        shutil.rmtree(folder_name)
        return "Folder deleted successfully!"

    return "Folder not found!"


# ---------------- SIDEBAR ----------------

option = st.sidebar.selectbox(
    "Choose Operation",
    (
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder",
    ),
)


# ---------------- UI ----------------

if option == "Create File":

    st.subheader("Create File")

    file_name = st.text_input("Enter file name")
    content = st.text_area("Enter file content")

    if st.button("Create"):
        result = create_file(file_name, content)
        st.success(result)


elif option == "Read File":

    st.subheader("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read"):
        result = read_file(file_name)
        st.text(result)


elif option == "Update File":

    st.subheader("Update File")

    file_name = st.text_input("Enter file name")

    mode = st.radio("Choose Update Mode", ("Overwrite", "Append"))

    content = st.text_area("Enter content")

    if st.button("Update"):
        result = update_file(file_name, content, mode)
        st.success(result)


elif option == "Delete File":

    st.subheader("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete"):
        result = delete_file(file_name)
        st.success(result)


elif option == "Rename File":

    st.subheader("Rename File")

    old_name = st.text_input("Enter old file name")

    new_name = st.text_input("Enter new file name")

    if st.button("Rename"):
        result = rename_file(old_name, new_name)
        st.success(result)


elif option == "Create Folder":

    st.subheader("Create Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Create Folder"):
        result = create_folder(folder_name)
        st.success(result)


elif option == "Delete Folder":

    st.subheader("Delete Folder")

    folder_name = st.text_input("Enter folder name")

    if st.button("Delete Folder"):
        result = delete_folder(folder_name)
        st.success(result)
