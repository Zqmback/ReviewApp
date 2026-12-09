Review = "Добрый день. Спасибо за быстрое обслуживание. Ответили сразу после моего звонка, приехали уже через несколько часов и починили все меньше чем за час. Остался доволен. Буду пользоваться вашими услугами и впредь и посоветую всем знакомым.\n\nСпасибо за работу!"

NewReview = ""
Lines = Review.split("\n")

for Line in Lines:
    if len(Line) > 10:
        Words = Line.split(" ")
        for i in range(len(Words)):
            if i == len(Words)//2:
                NewReview = NewReview + Words[i] + "\n"
            else:
                NewReview = NewReview + Words[i] + " "
        NewReview = NewReview + "\n"

NewReview = NewReview[:-3]
print(repr(NewReview))