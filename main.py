from tkinter import *

window = Tk()
window.title('Window of sample Tkinter')
window.geometry('300x300')

greeting = Label(text='Hello User', fg='White', bg='Black')

button = Button(text="Click Me", fg='Black', bg='White')

entry = Entry(fg='Yellow', bg='Blue', width=30)

greeting.pack()
button.pack()
entry.pack()

frame = Frame(master=window, relief = RAISED , borderwidth=30)
frame.pack()
lable = Label(master=frame, text='Sample Frame' )
lable.pack()

textbox = Text(fg='Green', bg='Yellow')
textbox.pack()
window.mainloop()