import tkinter as tk

Form1 = tk.Tk()
BackColor = "#dee5f6"

def LoginPress():
    return

def RegisterPress():
    return

def CreateForm1():
    Form1.title("Регистрация/Вход")
    Form1.geometry("700x500")
    Form1.configure(bg=BackColor)
    Form1.resizable(False, False)
    return

def CreateForm1Elements():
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

    btnLogin = tk.Button(Form1, text="Login", command = LoginPress(), width = 7, height = 1)
    btnLogin.place(x=txtPosX, y=txtPosY + 70)

    btnRegister = tk.Button(Form1, text="Register", command = RegisterPress(), width = 7, height = 1)
    btnRegister.place(x=txtPosX + 100, y=txtPosY + 70)
    return


CreateForm1()
CreateForm1Elements()


Form1.mainloop()