import tkinter as tk
import tkinter.messagebox
from tkinter import ttk
from pathlib import Path
import json

Form = tk.Tk()
BackColor = "#d4d4d4"

def AverageRating():
    SummRating = 0
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)
    for key in Data:   
        SummRating = SummRating + Data[key]["Rating"]
        #print(Data[key]["Rating"])
    CountElementsInData = len(Data)
    AverageRatingFloat = SummRating/CountElementsInData
    AverageRatingFloat = round(AverageRatingFloat, 1)
    return AverageRatingFloat

def AverageRatingForCategory(Category):
    SummRating = 0
    CountElements = 0
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)
    for key in Data:   
        if Data[key]["Category"] == Category:
            SummRating = SummRating + Data[key]["Rating"]
            CountElements = CountElements + 1
            #print(Data[key]["Rating"])
    AverageRatingFloat = SummRating/CountElements
    AverageRatingFloat = round(AverageRatingFloat, 1)
    AverageRatingStr = str(AverageRatingFloat)
    return AverageRatingStr

def LoginPress(txtLogin, txtPassword):
    with open("users.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    Login = txtLogin.get()
    Password = txtPassword.get()

    if not Login in Data:
        print("Такого логина не существует")
        tk.messagebox.showinfo("Предупреждение", "Такого логина не существует")
        return
    
    if Password != Data[Login]["password"]:
        print("Неправильный пароль")
        tk.messagebox.showinfo("Предупреждение", "Неправильный пароль")
        return

    if Data[Login]["role"] == "admin":
        print("Вы вошли в аккаунт, admin!")

        ClearForm()
        CreateForm3Elements(Login)
    else:
        print("Вы вошли в аккаунт, user!")

        ClearForm()
        CreateForm2Elements(Login)

def RegisterPress(txtLogin, txtPassword):
    with open("users.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    Login = txtLogin.get()
    Password = txtPassword.get()

    if Login in Data:
        print("Такой логин уже существует")
        tk.messagebox.showinfo("Предупреждение", "Такой логин уже существует")
        return
    
    user = {}
    user["login"] = Login
    user["password"] = Password
    user["role"] = "user"
    Data[Login] = user

    with open("users.json", "w", encoding="utf-8") as f:
        json.dump(Data, f, ensure_ascii=False, indent=2)

    return

def ReviewCut(Review):
    NewReview = Review
    MaxLengthLine = 59

    i = MaxLengthLine
    while i < len(NewReview):
        if NewReview[i] == " ":
            NewReview = NewReview[:i] + "\n" + NewReview[(i+1):]
            i = i + MaxLengthLine
        else:
            if i > 0:
                i = i - 1
            else:
                return NewReview
        
    return NewReview

def SaveReview(Login, Category, Rating, Review):
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    #Review = ReviewCut(Review)
    
    user = {}
    user["login"] = Login
    user["Category"] = Category
    user["Rating"] = Rating
    user["Review"] = Review
    Data[Login + "_" + Category] = user
    with open("reviews.json", "w", encoding="utf-8") as f:
        json.dump(Data, f, ensure_ascii=False, indent=2)
    return

def ExitToForm1():
    ClearForm()
    CreateForm1Elements()
    return

def CreateForm1():
    Form.title("Регистрация/Вход")
    Form.geometry("700x500")
    Form.configure(bg=BackColor)
    Form.resizable(False, False)
    return

def ClearForm():
    for widget in Form.winfo_children():
        widget.destroy()

def CreateForm1Elements():

    txtPosX = 200
    txtPosY = 200
    
    txtLogin = tk.Entry(Form, width=30)
    txtLogin.place(x=txtPosX, y=txtPosY)

    lblLogin = tk.Label(Form, text = "Login", background = BackColor)
    lblLogin.place(x=txtPosX-60, y=txtPosY)

    txtPassword = tk.Entry(Form, width=30)
    txtPassword.place(x=txtPosX, y=txtPosY + 30)

    lblPassword = tk.Label(Form, text = "Password", background = BackColor)
    lblPassword.place(x=txtPosX-60, y=txtPosY + 30)

    btnLogin = tk.Button(Form, text="Login", command = lambda: LoginPress(
        txtLogin, txtPassword
    ), width = 7, height = 1)
    btnLogin.place(x=txtPosX, y=txtPosY + 70)

    btnRegister = tk.Button(Form, text="Register", command = lambda: RegisterPress(
        txtLogin, txtPassword
    ), width = 7, height = 1)
    btnRegister.place(x=txtPosX + 100, y=txtPosY + 70)
    return

def CreateForm2Elements(Login):
    lblUserName = tk.Label(Form, text = "User: " + Login, background = BackColor)
    lblUserName.place(x=20, y=20)

    lblAverageRating = tk.Label(Form, text = "Средний рейтинг: " + str(AverageRating()), background = BackColor)
    lblAverageRating.place(x=20, y= 50)

    lblCategory = tk.Label(Form, text = "Категория:", background = BackColor)
    lblCategory.place(x=20, y= 100)

    Categories = ["Сервис", "Качество товара", "Скорость работы", "ИТ-поддержка"]
    comboCategory = ttk.Combobox(Form, values=Categories, state="readonly", width=30)
    comboCategory.place(x = 20, y = 120)
    comboCategory.set(Categories[0])

    lblRating = tk.Label(Form, text = "Оценка:", background = BackColor)
    lblRating.place(x=20, y= 160)

    rating_var = tk.IntVar(value=5)
    for value in range(1, 6):
        tk.Radiobutton(Form, bg = BackColor, text=str(value), value=value, variable=rating_var).place(x=-30 + value*50, y=200)

    lblExplanation = tk.Label(Form, text = "Отзыв (Необязателен):", background = BackColor)
    lblExplanation.place(x=20, y= 230)

    txtReview = tk.Text(Form, width=60, height=10, wrap="word")
    txtReview.place(x=20, y=250)

    btnSaveReview = tk.Button(Form, text="Save Review", command=lambda: SaveReview(
        Login,
        comboCategory.get(),
        rating_var.get(),
        txtReview.get("1.0", "end").strip()
    ), width = 10, height = 1)
    btnSaveReview.place(x=20, y=420)
    btnExit = tk.Button(Form, text="Exit", command = ExitToForm1, width = 7, height = 1)
    btnExit.place(x=620, y=20)
    
    return

def TableInsertForForm3(Data, key, tree):
    Review = Data[key]["Review"]
    if Review == "":
        tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                       Data[key]["Rating"], "<<Пользователь не оставил отзыв>>"))
        return

    Review = ReviewCut(Review)
    Lines = Review.split("\n")

    if len(Lines) == 1:
        tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                       Data[key]["Rating"], Review))
        return
            
    tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                    Data[key]["Rating"], Lines[0]))
    for Line in Lines[1:]: 
        tree.insert("", "end", values=("", "", "", Line))

def CreateTableForForm3(tree):
    tree.heading("login", text="Логин")
    tree.heading("category", text="Категория")
    tree.heading("rating", text="Оценка")
    tree.heading("review", text="Отзыв")
    
    tree.column("login", width=100)
    tree.column("category", width=130)
    tree.column("rating", width=60, anchor="center")
    tree.column("review", width=370)

    tree.place(x=20, y=230, width=660, height=250)

    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)
        for key in Data:   
            TableInsertForForm3(Data, key, tree)


def UpdateTableForForm3(tree, Rating, Category):
    for row in tree.get_children():
        tree.delete(row)
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    for key in Data:
        Review = Data[key]
        RatingValue = Review["Rating"]

        if Rating == "Отрицательные (1-3)":
            RatingMatch = RatingValue in (1, 2, 3)
        elif Rating == "Положительные (4-5)":
            RatingMatch = RatingValue in (4, 5)
        elif Rating == "Все":
            RatingMatch = True
        else: 
            RatingMatch = RatingValue == int(Rating)

        if not RatingMatch:
            continue

        if Category != "Все" and Review["Category"] != Category:
            continue

        TableInsertForForm3(Data, key, tree)
    pass

def CreateForm3Elements(Login):
    lblAdminName = tk.Label(Form, text="Admin: " + Login, background=BackColor)
    lblAdminName.place(x=20, y=20)

    lblAverage = tk.Label(Form, text="Общий средний балл: " + str(AverageRating()), background=BackColor)
    lblAverage.place(x=20, y=50)

    lblAverageService = tk.Label(Form, text="Сервис: " + AverageRatingForCategory("Сервис"), background=BackColor)
    lblAverageService.place(x=20, y=75)

    lblAverageQuality = tk.Label(Form, text="Качество товара: " + AverageRatingForCategory("Качество товара"), background=BackColor)
    lblAverageQuality.place(x=20, y=95)

    lblAverageSpeed = tk.Label(Form, text="Скорость работы: " + AverageRatingForCategory("Скорость работы"), background=BackColor)
    lblAverageSpeed.place(x=20, y=115)

    lblAverageSupport = tk.Label(Form, text="ИТ-поддержка: " + AverageRatingForCategory("ИТ-поддержка"), background=BackColor)
    lblAverageSupport.place(x=20, y=135)

    lblRatingFilter = tk.Label(Form, text="Фильтр по оценке:", background=BackColor)
    lblRatingFilter.place(x=20, y=175)

    RatingValues = ["Все", "1", "2", "3", "4", "5", "Отрицательные (1-3)", "Положительные (4-5)"]
    comboRatingFilter = ttk.Combobox(Form, values=RatingValues, state="readonly", width=22)
    comboRatingFilter.place(x=20, y=195)
    comboRatingFilter.set("Все")

    lblCategoryFilter = tk.Label(Form, text="Категория:", background=BackColor)
    lblCategoryFilter.place(x=250, y=175)

    Categories = ["Все", "Сервис", "Качество товара", "Скорость работы", "ИТ-поддержка"]
    comboCategoryFilter = ttk.Combobox(Form, values=Categories, state="readonly", width=20)
    comboCategoryFilter.place(x=250, y=195)
    comboCategoryFilter.set("Все")

    btnApply = tk.Button(Form, text="Применить", width=12, height=1, command=lambda: UpdateTableForForm3(
                                                tree, comboRatingFilter.get(), comboCategoryFilter.get()))
    btnApply.place(x=540, y=195)

    btnExit = tk.Button(Form, text="Exit", command=ExitToForm1, width=7, height=1)
    btnExit.place(x=620, y=20)

    columns = ("login", "category", "rating", "review")
    tree = ttk.Treeview(Form, columns=columns, show="headings")
    
    CreateTableForForm3(tree)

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
            json.dump({}, ReviewsJson, ensure_ascii=False, indent=2)

# if not any(User["login"] == "admin" for User in data):
#     data.append({"login": "admin", "password": "admin123", "role": "admin"})

CreateUserJson()
CreateReviewsJson()
CreateForm1()
CreateForm1Elements()

Form.mainloop()