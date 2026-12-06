import tkinter as tk
from pathlib import Path
import json

Form1 = tk.Tk()
BackColor = "#dee5f6"

def LoginPress():
    with open("users.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    Login = txtLogin.get()
    Password = txtPassword.get()

    if not Login in Data:
        print("Такого логина не существует")
        return
    
    if Password != Data[Login]["password"]:
        print("Неправильный пароль")
        return

    if Data[Login]["role"] == "admin":
        print("Вы вошли в аккаунт, admin!")
    else:
        print("Вы вошли в аккаунт, user!")

    

def RegisterPress():
    with open("users.json", "r", encoding="utf-8") as f:
        Data = json.load(f)
    
    Login = txtLogin.get()
    Password = txtPassword.get()

    if Login in Data:
        print("Такой логин уже существует")
        return
    
    user = {}
    user["login"] = Login
    user["password"] = Password
    user["role"] = "user"
    Data[Login] = user

    with open("users.json", "w", encoding="utf-8") as f:
        json.dump(Data, f, ensure_ascii=False, indent=2)

    return

def CreateForm1():
    Form1.title("Регистрация/Вход")
    Form1.geometry("700x500")
    Form1.configure(bg=BackColor)
    Form1.resizable(False, False)
    return

def CreateForm1Elements():
    global txtLogin, txtPassword

    txtPosX = 200
    txtPosY = 200
    
    txtLogin = tk.Entry(Form1, width=30)
    txtLogin.place(x=txtPosX, y=txtPosY)

    lblLogin = tk.Label(Form1, text = "Login", background = BackColor)
    lblLogin.place(x=txtPosX-60, y=txtPosY)

    txtPassword = tk.Entry(Form1, width=30)
    txtPassword.place(x=txtPosX, y=txtPosY + 30)

    lblPassword = tk.Label(Form1, text = "Password", background = BackColor)
    lblPassword.place(x=txtPosX-60, y=txtPosY + 30)

    btnLogin = tk.Button(Form1, text="Login", command = LoginPress, width = 7, height = 1)
    btnLogin.place(x=txtPosX, y=txtPosY + 70)

    btnRegister = tk.Button(Form1, text="Register", command = RegisterPress, width = 7, height = 1)
    btnRegister.place(x=txtPosX + 100, y=txtPosY + 70)
    return

def CreateUserJson():
    if Path("users.json").exists() == False:
        with open("users.json", "w", encoding="utf-8") as UsersJson:
            admin = {}
            admin["login"] = "admin"
            admin["password"] = "admin123"
            admin["role"] = "admin"
            data = {}
            data["admin"] = admin

            json.dump(data, UsersJson, ensure_ascii=False, indent=2)
def CreateReviewsJson():
    if Path("reviews.json").exists() == False:
        with open("reviews.json", "w", encoding="utf-8") as ReviewsJson:
            json.dump([], ReviewsJson, ensure_ascii=False, indent=2)

# if not any(User["login"] == "admin" for User in data):
#     data.append({"login": "admin", "password": "admin123", "role": "admin"})

CreateUserJson()
CreateReviewsJson()
CreateForm1()
CreateForm1Elements()


Form1.mainloop()