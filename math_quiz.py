from tkinter import *
from tkinter import messagebox
import random

FONT = "Courier New"

root = Tk()
root.title("Maths Quiz")
root.minsize(480, 100)
root.resizable(False, False)
root.config(bg="#22263d")

icon = PhotoImage(width=32, height=32) # used to change the icon of the application
icon.put("#c9a227", to=(0, 0, 32, 32))
icon.put("#22263d", to=(2, 2, 30, 30))
icon.put("#f5efdc", to=(6, 9, 16, 12))
icon.put("#f5efdc", to=(9, 6, 12, 15))
icon.put("#c9a227", to=(17, 21, 27, 24))
root.iconphoto(True, icon)

level = ""
score = 0
question = 0
attempt = 1
answer = 0

menuFrame = Frame(root, bg="#22263d")
quizFrame = Frame(root, bg="#22263d")
resultFrame = Frame(root, bg="#22263d")


def makeButton(parent, text, command, width=24):
    return Button(parent, text=text, command=command, width=width, font=(FONT, 13, "bold"),
                  bg="#c9a227", fg="#001111", activebackground="#f5efdc", relief=FLAT, pady=6)


def displayMenu():
    quizFrame.pack_forget()
    resultFrame.pack_forget()
    menuFrame.pack(padx=30, pady=25)


def randomInt():
    if level == "Easy":
        return random.randint(0, 9)
    elif level == "Moderate":
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    return random.choice(["+", "-"])


def startQuiz(chosen):
    global level, score, question
    level = chosen
    score = 0
    question = 0
    print("Level chosen:", level)
    menuFrame.pack_forget()
    resultFrame.pack_forget()
    quizFrame.pack(padx=30, pady=25)
    feedbackLabel.config(text="")
    displayProblem()


def displayProblem():
    global question, attempt, answer
    question = question + 1
    if question > 10:
        displayResults()
        return
    attempt = 1
    num1 = randomInt()
    num2 = randomInt()
    op = decideOperation()
    if op == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2
    print("Question", question, ":", num1, op, num2)
    counterLabel.config(text="Question " + str(question) + " of 10")
    scoreLabel.config(text="Score: " + str(score))
    problemLabel.config(text=str(num1) + " " + op + " " + str(num2) + " =")
    attemptLabel.config(text="Attempt 1 of 2 (10 points)")
    answerEntry.delete(0, END)
    answerEntry.focus_set()


def isCorrect(userAnswer):
    return userAnswer == answer


def checkAnswer(event=None):
    global score, attempt
    text = answerEntry.get().strip()
    try:
        userAnswer = int(text)
    except ValueError:
        messagebox.showwarning("Invalid input", "Please enter a whole number.")
        return
    if isCorrect(userAnswer):
        if attempt == 1:
            points = 10
        else:
            points = 5
        score = score + points
        feedbackLabel.config(text="Correct! +" + str(points) + " points", fg="#8fc49a")
        displayProblem()
    elif attempt == 1:
        attempt = 2
        attemptLabel.config(text="Attempt 2 of 2 (5 points)")
        feedbackLabel.config(text="Not quite. Try once more!", fg="#e08a7d")
        answerEntry.delete(0, END)
    else:
        feedbackLabel.config(text="Wrong. The correct answer was " + str(answer), fg="#e08a7d")
        displayProblem()


def leaveQuiz():
    if messagebox.askyesno("Back", "Leave this quiz? Your progress will be lost."):
        displayMenu()


def displayResults(): # used to display the student rank
    quizFrame.pack_forget()
    resultFrame.pack(padx=30, pady=25)
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"
    print("Final score:", score, "/ 100  Grade:", grade)
    finalScoreLabel.config(text=str(score) + " / 100")
    gradeLabel.config(text="Grade: " + grade)
    root.update_idletasks()
    if messagebox.askyesno("Play again?", "You scored " + str(score) + "/100 (Grade " + grade + ").\nPlay again?"):
        displayMenu()


Label(menuFrame, text="MATHS QUIZ", font=(FONT, 32, "bold"), bg="#22263d", fg="#c9a227").pack(pady=(10, 5))
Label(menuFrame, text="10 questions, 100 points", font=(FONT, 12), bg="#22263d", fg="#f5efdc").pack()
Label(menuFrame, text="Choose a difficulty", font=(FONT, 15, "bold"), bg="#22263d", fg="#f5efdc").pack(pady=(20, 10))
makeButton(menuFrame, "EASY (single digit)", lambda: startQuiz("Easy")).pack(pady=5)
makeButton(menuFrame, "MODERATE (double digit)", lambda: startQuiz("Moderate")).pack(pady=5)
makeButton(menuFrame, "ADVANCED (4 digit)", lambda: startQuiz("Advanced")).pack(pady=5)
makeButton(menuFrame, "QUIT", root.destroy, 12).pack(pady=(20, 0))

counterLabel = Label(quizFrame, font=(FONT, 12, "bold"), bg="#22263d", fg="#f5efdc")
counterLabel.pack()
scoreLabel = Label(quizFrame, font=(FONT, 12, "bold"), bg="#22263d", fg="#c9a227")
scoreLabel.pack()
problemLabel = Label(quizFrame, font=(FONT, 32, "bold"), bg="#2f3557", fg="#f5efdc", width=14, pady=15)
problemLabel.pack(pady=15)
answerEntry = Entry(quizFrame, font=(FONT, 22, "bold"), width=10, justify=CENTER, bg="#f5efdc", fg="#001111")
answerEntry.pack(ipady=6)
answerEntry.bind("<Return>", checkAnswer)
attemptLabel = Label(quizFrame, font=(FONT, 11), bg="#22263d", fg="#f5efdc")
attemptLabel.pack(pady=5)
feedbackLabel = Label(quizFrame, font=(FONT, 12, "bold"), bg="#22263d", fg="#f5efdc", wraplength=450, height=2)
feedbackLabel.pack(pady=5)
makeButton(quizFrame, "SUBMIT", checkAnswer, 14).pack(pady=5)
makeButton(quizFrame, "BACK", leaveQuiz, 14).pack(pady=5)

Label(resultFrame, text="QUIZ COMPLETE", font=(FONT, 26, "bold"), bg="#22263d", fg="#c9a227").pack(pady=(10, 10))
Label(resultFrame, text="YOUR SCORE", font=(FONT, 12), bg="#22263d", fg="#f5efdc").pack()
finalScoreLabel = Label(resultFrame, font=(FONT, 38, "bold"), bg="#22263d", fg="#f5efdc")
finalScoreLabel.pack()
gradeLabel = Label(resultFrame, font=(FONT, 28, "bold"), bg="#22263d", fg="#c9a227")
gradeLabel.pack(pady=8)
makeButton(resultFrame, "PLAY AGAIN", lambda: startQuiz(level), 14).pack(pady=(15, 5))
makeButton(resultFrame, "BACK", displayMenu, 14).pack(pady=5)
makeButton(resultFrame, "QUIT", root.destroy, 14).pack(pady=5)

displayMenu()
root.mainloop()