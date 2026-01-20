import tkinter
import random
root=tkinter.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x250")
choices=["Rock","Paper","Scissors"]
user_choice_label=tkinter.Label(root,text="Your Choice: ")
computer_choice_label=tkinter.Label(root,text="Computer Choice: ")
result_label=tkinter.Label(root,text="")
def play(choice):
    computer_choice=random.choice(choices)
    user_choice_label.config(text="Your Choice: "+choice)
    computer_choice_label.config(text="Computer Choice: "+computer_choice)
    if choice==computer_choice:
        result="Tie"
    elif (choice=="Rock" and computer_choice=="Scissors") or (choice=="Paper" and computer_choice=="Rock") or (choice=="Scissors" and computer_choice=="Paper"):
        result="You Win"
    else:
        result="You Lose"
    result_label.config(text="Result: "+result)
rock_button=tkinter.Button(root,text="Rock",command=lambda:play("Rock"))
paper_button=tkinter.Button(root,text="Paper",command=lambda:play("Paper"))
scissors_button=tkinter.Button(root,text="Scissors",command=lambda:play("Scissors"))
user_choice_label.pack()
computer_choice_label.pack()
result_label.pack()
rock_button.pack()
paper_button.pack()
scissors_button.pack()
root.mainloop()
