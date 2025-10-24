#----------------------------------------------------------
#IMPORTS
#----------------------------------------------------------
from tkinter import*
import tkinter as tk
from tkinter import font as tkFont
#----------------------------------------------------------
#CONSTANTS
#----------------------------------------------------------
root = Tk()
root.title("CALCULATOR")
arial=tkFont.Font(family="Arial Rounded MT Bold",size="16")
#----------------------------------------------------------
#SUBPROGRAM
#----------------------------------------------------------
#--inputs
def buttonClick(number):
    current=e.get()
    e.delete(0,END)
    e.insert(0,str(current)+str(number))
#--fuctions
def button_Clear():
    e.delete(0,END)
#---------------------------------------
def button_Back():
    x=e.get()
    c=len(x)
    d=c-1
    f=x[0:d]
    e.delete(0,END)
    e.insert(0,str(f))
#---------------------------------------
def additionfun():
    x=e.get().split("+")
    c=len(x)
    a=0
    for i in range(0,c):
        a=a+int(x[i])
    e.delete(0,END)
    e.insert(0,str(a))
#---------------------------------------
def subfun():
    x=e.get().split("-")
    c=len(x)
    a=0
    for i in range(0,c-1):
        a=a+int(x[i+1])
    b=int(x[0])
    f=b-a
    e.delete(0,END)
    e.insert(0,str(f))
#---------------------------------------
def multifun():
    x=e.get().split("*")
    c=len(x)
    a=int(x[0])
    for i in range(0,c-1):
        a=a*int(x[i+1])
    e.delete(0,END)
    e.insert(0,str(a))
#---------------------------------------
def divfun():
    x=e.get().split("/")
    c=len(x)
    a=int(x[0])
    for i in range(0,c-1):
        a=a/int(x[i+1])
    a=str(a)
    h=a.split(".")
    e.delete(0,END)
    e.insert(0,str(h[0]))
#---------------------------------------
def button_Equal():
    y=e.get()
    if "+" in y:
        additionfun()
    if "-" in y:
        subfun()
    if "*" in y:
        multifun()
    if "/" in y:
        divfun()
#----------------------------------------------------------
#MAIN PROGRAM
#----------------------------------------------------------
#Entry point
e = Entry (root,width="25",bg="#a3cdeb",fg="#000000",borderwidth="5",font=arial)
e.grid(row=0, column=0, columnspan=3, padx=10, pady=10)
#e.insert(0,"Enter Name:")
#e.pack()
#---------------------------------------
#define buttons
#--numbers
button1 = Button(root,text="1", padx=40, pady=20,command=lambda:buttonClick(1), bg="#2f5f81",fg="#FFFFFF",font=arial)
button2 = Button(root,text="2", padx=40, pady=20,command=lambda:buttonClick(2), bg="#2f5f81",fg="#FFFFFF",font=arial)
button3 = Button(root,text="3", padx=40, pady=20,command=lambda:buttonClick(3), bg="#2f5f81",fg="#FFFFFF",font=arial)
button4 = Button(root,text="4", padx=40, pady=20,command=lambda:buttonClick(4), bg="#2f5f81",fg="#FFFFFF",font=arial)
button5 = Button(root,text="5", padx=40, pady=20,command=lambda:buttonClick(5), bg="#2f5f81",fg="#FFFFFF",font=arial)
button6 = Button(root,text="6", padx=40, pady=20,command=lambda:buttonClick(6), bg="#2f5f81",fg="#FFFFFF",font=arial)
button7 = Button(root,text="7", padx=40, pady=20,command=lambda:buttonClick(7), bg="#2f5f81",fg="#FFFFFF",font=arial)
button8 = Button(root,text="8", padx=40, pady=20,command=lambda:buttonClick(8), bg="#2f5f81",fg="#FFFFFF",font=arial)
button9 = Button(root,text="9", padx=40, pady=20,command=lambda:buttonClick(9), bg="#2f5f81",fg="#FFFFFF",font=arial)
button0 = Button(root,text="0", padx=40, pady=20,command=lambda:buttonClick(0), bg="#2f5f81",fg="#FFFFFF",font=arial)
#--Functions
buttonAdd = Button(root,text="+", padx=40, pady=20,command=lambda:buttonClick("+"), bg="#2F2744",fg="#FFFFFF",font=arial)
buttonClear = Button(root,text="CLEAR",padx=68, pady=20,command=button_Clear,bg="#ff4769",fg="#FFFFFF",font=arial)
buttonEqual = Button(root,text="=", padx=40, pady=20,command=button_Equal, bg="#3B7436",fg="#FFFFFF",font=arial)
buttonTimes = Button(root,text="*", padx=40, pady=20,command=lambda:buttonClick("*"), bg="#2F2744",fg="#FFFFFF",font=arial)
buttonDiv = Button(root,text="/", padx=42, pady=20,command=lambda:buttonClick("/"), bg="#2F2744",fg="#FFFFFF",font=arial)
buttonSub = Button(root,text="-", padx=42, pady=20,command=lambda:buttonClick("-"), bg="#2F2744",fg="#FFFFFF",font=arial)
buttonBack = Button(root,text="<", padx=40, pady=20,command=button_Back, bg="#57052B",fg="#FFFFFF",font=arial)
#---------------------------------------
#dsplay and position buttons
#row7
buttonClear.grid(row=6, column=0, columnspan=2, padx=1, pady=1)
buttonEqual.grid(row=6, column=2, columnspan=1, padx=1, pady=1)
#row6
buttonBack.grid(row=5, column=0, columnspan=1, padx=1, pady=1)
buttonSub.grid(row=5, column=1, columnspan=1, padx=1, pady=1)
buttonDiv.grid(row=5, column=2, columnspan=1, padx=1, pady=1)
#row5
button0.grid(row=4, column=0, columnspan=1, padx=1, pady=1)
buttonAdd.grid(row=4, column=1, columnspan=1, padx=1, pady=1)
buttonTimes.grid(row=4, column=2, columnspan=1, padx=1, pady=1)
#row4
button1.grid(row=3, column=0, columnspan=1, padx=1, pady=1)
button2.grid(row=3, column=1, columnspan=1, padx=1, pady=1)
button3.grid(row=3, column=2, columnspan=1, padx=1, pady=1)
#row3
button4.grid(row=2, column=0, columnspan=1, padx=1, pady=1)
button5.grid(row=2, column=1, columnspan=1, padx=1, pady=1)
button6.grid(row=2, column=2, columnspan=1, padx=1, pady=1)
#row2
button7.grid(row=1, column=0, columnspan=1, padx=1, pady=1)
button8.grid(row=1, column=1, columnspan=1, padx=1, pady=1)
button9.grid(row=1, column=2, columnspan=1, padx=1, pady=1)
#---------------------------------------
#----------------------------------------------------------
#END COMMENTS
#----------------------------------------------------------





root.mainloop()
