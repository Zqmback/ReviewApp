import tkinter as tk
import tkinter.messagebox
from tkinter import ttk
from pathlib import Path
from datetime import datetime
import json

Form = tk.Tk()
BackColor = "#8da6d6"

def AverageRating():
    SummRating = 0
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)
    for key in Data:   
        SummRating = SummRating + Data[key]["Rating"]
        #print(Data[key]["Rating"])
    CountElementsInData = len(Data)
    if CountElementsInData != 0:
        AverageRatingFloat = SummRating/CountElementsInData
        AverageRatingFloat = round(AverageRatingFloat, 1)
        return AverageRatingFloat
    else: return 0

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
    if CountElements != 0:
        AverageRatingFloat = SummRating/CountElements
        AverageRatingFloat = round(AverageRatingFloat, 1)
        AverageRatingStr = str(AverageRatingFloat)
        return AverageRatingStr
    else: return "0"

def LoginPress(txtLogin, txtPassword):
    with open("admins.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    Login = txtLogin.get()
    Password = txtPassword.get()

    if not Login in Data:
        print(Login)
        print("Такого логина не существует")
        tk.messagebox.showinfo("Предупреждение", "Админа с данным логином не существует")
        return
    
    if Password != Data[Login]["password"]:
        print("Неправильный пароль")
        tk.messagebox.showinfo("Предупреждение", "Неправильный пароль")
        return

    
    print("Вы вошли в аккаунт, admin!")

    ClearForm()
    CreateForm3Elements(Login)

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

def SaveReview(Login, Category, Rating, Review, Date):
    if len(Login)<3:
        tk.messagebox.showinfo("Предупреждение", "Имя не может быть короче 3-х символов")
        return 
    if len(Review)==0:
            tk.messagebox.showinfo("Предупреждение", "Отзыв не может быть пустым")
            return 
    with open("reviews.json", "r", encoding="utf-8") as f:
        Data = json.load(f)

    #Review = ReviewCut(Review)
    
    user = {}
    user["login"] = Login
    user["Category"] = Category
    user["Rating"] = Rating
    user["Review"] = Review
    user["Date"] = Date
    Data[len(Data)+1] = user
    with open("reviews.json", "w", encoding="utf-8") as f:
        json.dump(Data, f, ensure_ascii=False, indent=2)
        ExitToForm0()
        tk.messagebox.showinfo("Успех!", "Отзыв успешно оставлен")
    return

def ExitToForm0():
    ClearForm()
    CreateForm0Elements()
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

def OpenForm1():
    ClearForm()
    CreateForm1Elements()
    return

def OpenForm2():
    ClearForm()
    CreateForm2Elements()
    return

def CreateForm0Elements():
    btnUser = tk.Button(Form, text="Войти как Пользователь", command = lambda: OpenForm2(), width = 20, height = 3)
    btnUser.place(x = 250, y = 180)

    btnAdmin = tk.Button(Form, text="Войти как Админ", command = lambda: OpenForm1(), width = 20, height = 3)
    btnAdmin.place(x = 250, y = 250)
    return

def CreateForm1Elements():
    txtPosX = 200
    txtPosY = 200
    
    txtLogin = tk.Entry(Form, width=30)
    txtLogin.place(x=txtPosX, y=txtPosY)

    lblLogin = tk.Label(Form, text = "Login", background = BackColor)
    lblLogin.place(x=txtPosX-60, y=txtPosY)

    txtPassword = tk.Entry(Form, width=30, show="*")
    txtPassword.place(x=txtPosX, y=txtPosY + 30)

    lblPassword = tk.Label(Form, text = "Password", background = BackColor)
    lblPassword.place(x=txtPosX-60, y=txtPosY + 30)

    btnLogin = tk.Button(Form, text="Login", command = lambda: LoginPress(
        txtLogin, txtPassword
    ), width = 7, height = 1)
    btnLogin.place(x=txtPosX - 60, y=txtPosY + 70)

    btnExit = tk.Button(Form, text="Exit", command = ExitToForm0, width = 7, height = 1)
    btnExit.place(x=620, y=20)
    return

def CreateForm2Elements():
    lblAverageRating = tk.Label(Form, text = "Средний рейтинг: " + str(AverageRating()), background = BackColor)
    lblAverageRating.place(x=20, y= 45)

    lblName = tk.Label(Form, text = "Логин:", background = BackColor)
    lblName.place(x= 20, y= 80)

    txtUserName = tk.Entry(Form, width=25)
    txtUserName.place(x=65, y=80)

    Date = datetime.now().strftime("%Y.%m.%d")
    Time = datetime.now().strftime("%H:%M")
    lblDate = tk.Label(Form, text = "Дата: " + Date + " | Время: " + Time, background = BackColor)
    lblDate.place(x=300, y= 80)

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

    lblExplanation = tk.Label(Form, text = "Отзыв:", background = BackColor)
    lblExplanation.place(x=20, y= 230)

    txtReview = tk.Text(Form, width=60, height=10, wrap="word")
    txtReview.place(x=20, y=250)

    btnSaveReview = tk.Button(Form, text="Save Review", command=lambda: SaveReview(
        txtUserName.get(),
        comboCategory.get(),
        rating_var.get(),
        txtReview.get("1.0", "end").strip(),
        Date + "  " + Time
    ), width = 10, height = 1)
    btnSaveReview.place(x=20, y=420)
    btnExit = tk.Button(Form, text="Exit", command = ExitToForm0, width = 7, height = 1)
    btnExit.place(x=620, y=20)
    
    return

def TableInsertForForm3(Data, key, tree):
    Rating = Data[key]["Rating"]
    Tag = ""
    if Rating in (1, 2):
        Tag = "critical"
    if Rating in (3, 4, 5):
        Tag = "standart"

    Review = Data[key]["Review"]
    if Review == "":
        tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                       Data[key]["Rating"], "<<Пользователь не оставил отзыв>>", Data[key]["Date"]),
                                       tags=(Tag))
        return

    Review = ReviewCut(Review)
    Lines = Review.split("\n")

    if len(Lines) == 1:
        tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                       Data[key]["Rating"], Review, Data[key]["Date"]),
                                       tags=(Tag))
        return
            
    tree.insert("", "end", values=(Data[key]["login"], Data[key]["Category"],
                                    Data[key]["Rating"], Lines[0], Data[key]["Date"]),
                                    tags=(Tag))
    for Line in Lines[1:]: 
        tree.insert("", "end", values=("", "", "", Line),
                               tags=(Tag))

def CreateTableForForm3(tree):
    tree.tag_configure("critical", background="#ff0000", foreground="#FFFFFF")
    tree.tag_configure("standart", background="#ffffff", foreground="#000000")
    tree.heading("login", text="Логин")
    tree.heading("category", text="Категория")
    tree.heading("rating", text="Оценка")
    tree.heading("review", text="Отзыв")
    tree.heading("date", text="Дата")
    
    tree.column("login", width=100)
    tree.column("category", width=130)
    tree.column("rating", width=60, anchor="center")
    tree.column("review", width=275)
    tree.column("date", width=95)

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

        if Rating == "Отрицательные (1-2)":
            RatingMatch = RatingValue in (1, 2)
        elif Rating == "Положительные (3-5)":
            RatingMatch = RatingValue in (3, 4, 5)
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

    RatingValues = ["Все", "1", "2", "3", "4", "5", "Отрицательные (1-2)", "Положительные (3-5)"]
    comboRatingFilter = ttk.Combobox(Form, values=RatingValues, state="readonly", width=22)
    comboRatingFilter.place(x=20, y=195)
    comboRatingFilter.set("Все")
    comboRatingFilter.bind("<<ComboboxSelected>>", lambda event: UpdateTableForForm3(
                                                    tree, comboRatingFilter.get(), comboCategoryFilter.get()))
    
    lblCategoryFilter = tk.Label(Form, text="Категория:", background=BackColor)
    lblCategoryFilter.place(x=250, y=175)
    
    Categories = ["Все", "Сервис", "Качество товара", "Скорость работы", "ИТ-поддержка"]
    comboCategoryFilter = ttk.Combobox(Form, values=Categories, state="readonly", width=20)
    comboCategoryFilter.bind("<<ComboboxSelected>>", lambda event: UpdateTableForForm3(
                                                tree, comboRatingFilter.get(), comboCategoryFilter.get()))
    comboCategoryFilter.place(x=250, y=195)
    comboCategoryFilter.set("Все")

    btnExit = tk.Button(Form, text="Exit", command=ExitToForm0, width=7, height=1)
    btnExit.place(x=620, y=20)

    columns = ("login", "category", "rating", "review", "date")
    tree = ttk.Treeview(Form, columns=columns, show="headings")
    
    CreateTableForForm3(tree)

    return

def CreateUserJson():
    if Path("admins.json").exists() == False:
        with open("admins.json", "w", encoding="utf-8") as UsersJson:
            admin = {}
            admin["password"] = "admin"
            data = {}
            data["Kin"] = admin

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
CreateForm0Elements()

Form.mainloop()