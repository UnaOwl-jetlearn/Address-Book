
from tkinter import *
from tkinter import messagebox, filedialog
import json


window = Tk()

window.geometry("1000x750")
window.title("Address Book")
window.config(background="lightgreen")

title = Label(window, text="Address Book", font=("arial",30),bg="lightgreen")
title.place(x=300,y=30)

address_book = {}

def add_text():
    name_val = name_entry.get()
    birthday_val = birthday_entry.get()
    address_val = address_entry.get()
    phone_val = phone_entry.get()
    email_val = email_entry.get()

    address_book[name_val] = (birthday_val, address_val, phone_val, email_val)
    if name_val not in textbox.get(0,END):
        textbox.insert(END,name_val)
    messagebox.showinfo("Contact Added","Your Contact Has Been Added")

    name_entry.delete(0,END)
    birthday_entry.delete(0,END)
    address_entry.delete(0,END)
    phone_entry.delete(0,END)
    email_entry.delete(0,END)

def edit_text():
    # Extracts current selected contact and stores it in a variable
    selected_name = textbox.get(textbox.curselection())
    contact_info = address_book[selected_name]

    name_entry.delete(0,END)
    birthday_entry.delete(0,END)
    address_entry.delete(0,END)
    phone_entry.delete(0,END)
    email_entry.delete(0,END)

    name_entry.insert(0,selected_name)
    birthday_entry.insert(0,contact_info[0])
    address_entry.insert(0,contact_info[1])
    phone_entry.insert(0,contact_info[2])
    email_entry.insert(0,contact_info[3])

def delete_contact():
    selected_name = textbox.get(textbox.curselection())

    del address_book[selected_name]
    textbox.delete(textbox.curselection())
    messagebox.showinfo("Contact Deleted","Your Contact Has Been Deleted")


def save_file():
    filename = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON Files","*.json")]
    )

    if filename:
        with open(filename,"w",encoding="utf-8") as file:
            json.dump(address_book,file)

        messagebox.showinfo("Saved","Your Address Book Has Been Saved")


def open_file():
    filename = filedialog.askopenfilename(
        filetypes=[("JSON Files","*.json")]
    )

    if filename:
        with open(filename,"r",encoding="utf-8") as file:
            contacts = json.load(file)

        address_book.clear()
        address_book.update(contacts)

        textbox.delete(0,END)

        for name in address_book:
            textbox.insert(END,name)

        messagebox.showinfo("Opened","Your Address Book Has Been Opened")


open_button = Button(window,text="Open",font=("arial",15),command=open_file)
open_button.place(x=650,y=80)

save_button = Button(window,text="Save",font=("arial",15),command=save_file)
save_button.place(x=740,y=80)

textbox = Listbox(window, width=65,height=25)
textbox.place(x=80,y=85)

name_title = Label(window,text="Name:",font=("arial",20),bg="lightgreen")
name_title.place(x=500,y=150)

birthday_title = Label(window,text="Birthday:",font=("arial",20),bg="lightgreen")
birthday_title.place(x=500,y=200)

address_title = Label(window,text="Address:",font=("arial",20),bg="lightgreen")
address_title.place(x=500,y=250)

phone_title = Label(window,text="Phone:",font=("arial",20),bg="lightgreen")
phone_title.place(x=500,y=300)

gender_title = Label(window,text="Gender:",font=("arial",20),bg="lightgreen")
gender_title.place(x=500,y=350)

name_entry = Entry(window, font=("arial",20))
name_entry.place(x=615,y=150)

birthday_entry = Entry(window, font=("arial",20))
birthday_entry.place(x=615,y=200)

address_entry = Entry(window, font=("arial",20))
address_entry.place(x=615,y=250)

phone_entry = Entry(window, font=("arial",20))
phone_entry.place(x=615,y=300)

gender = StringVar()
gender.set("F")

gender_f = Radiobutton(window,text="F",variable=gender,value="F",width=3,height=1,font=("arial",17),bg="lightgreen")
gender_m = Radiobutton(window,text="M",variable=gender,value="M",width=3,height=1,font=("arial",17),bg="lightgreen")

gender_f.place(x=615,y=350)
gender_m.place(x=720,y=350)

email_title = Label(window,text="Email:",font=("arial",20),bg="lightgreen")
email_title.place(x=500,y=400)

email_entry = Entry(window,font=("arial",20))
email_entry.place(x=615,y=400)

edit_button = Button(window,text="Edit",font=("arial",15),width=10,command=edit_text)
edit_button.place(x=80,y=520)

delete_button = Button(window,text="Delete",font=("arial",15),width=10,command=delete_contact)
delete_button.place(x=250,y=520)

update_button = Button(window,text="Update/Add",font=("arial",15),command=add_text)
update_button.place(x=740,y=470)

window.mainloop()
