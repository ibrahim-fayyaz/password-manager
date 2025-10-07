from json import JSONDecodeError
from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    numbers = '0123456789'
    symbols = '!#$%&()*+'
    min_letters = 4
    min_symbols = 3
    min_numbers = 3
    extra_chars = random.randint(0, 5)  # Randomly 0 to 5 extra characters
    password_pool = (
        [random.choice(letters) for _ in range(min_letters)] +
        [random.choice(symbols) for _ in range(min_symbols)] +
        [random.choice(numbers) for _ in range(min_numbers)]
    )
    all_characters = letters + numbers + symbols
    for _ in range(extra_chars):
        password_pool.append(random.choice(all_characters))
    random.shuffle(password_pool)
    final_password = ''.join(password_pool)
    password_entry.delete(0 , END)
    password_entry.insert(0 , final_password)
    pyperclip.copy(final_password)  # Copy password to clipboard 
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    email = email_entry.get()
    password = password_entry.get()
    website = web_entry.get()
    new_data = {website: {
                        "email": email,
                        "password": password }
    }
    if len(website) == 0 or len(password) == 0:
            messagebox.showerror(title="Error", message="Please don't leave any fields empty!")
    else:        
        is_ok = messagebox.askokcancel( message=f'These are the details entered: \nEmail/Username: "{email}"\nPassword: "{password}"\nIs it OK to save?' , title='Password Manager')
        if is_ok:
            try:
                with open("data.json", "r") as file:
                    data = json.load(file)
            except (FileNotFoundError, JSONDecodeError):
                with open("data.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                data.update(new_data)
                with open("data.json", "w") as file:
                    json.dump(data, file, indent=4)
            finally:
                web_entry.delete(0, END)
                password_entry.delete(0, END)
# ---------------------------- SEARCH FUNCTION ------------------------------- #
def search():
    web = web_entry.get()
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showerror(title="Error" , message="No Data File Found")
    else:
        if web in data:
            messagebox.showinfo(title=web, message=f"Email/Username: {data[web]["email"]} \nPassword: {data[web]["password"]}")
        else:
            messagebox.showinfo(title=web,
                                message=f"No details for the website '{web}' exists.")
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)
#Canvas
canvas = Canvas(width=200, height=200  , highlightthickness=0)                                    
img = PhotoImage(file="logo.png")
canvas.create_image(100 , 100 , image= img)
canvas.grid(row=0 , column=1)
#Labels
website_label = Label(text="Website: " )
website_label.grid(row=1 , column=0)
email_label = Label(text="Email/Username: " )
email_label.grid(row=2 , column=0)
password_label = Label(text="Password: ")
password_label.grid(row=3 , column=0)
#Entries
web_entry = Entry(width=21)
web_entry.grid(row=1 , column=1)
web_entry.focus()
email_entry = Entry(width=38)
email_entry.insert(0 , "@gmail.com")
email_entry.grid(row=2 , column=1 , columnspan=2)
password_entry = Entry(width=21)
password_entry.grid(row=3 , column=1)
#Buttons
password_button = Button(text="Generate Password" , command=password_generator)
password_button.grid(row=3, column=2)
add_button = Button(text="Add", width=36 , command=save)
add_button.grid(row=4, column=1 , columnspan=2)
search_button = Button(text="Search" , command=search , width= 13)
search_button.grid(row=1, column=2)

window.mainloop()
