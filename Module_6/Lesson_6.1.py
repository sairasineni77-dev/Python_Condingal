from tkinter import *

root =  Tk()
root.geometry("400x300")
root.title("main")

def topwin():
    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")
    
    lab_2 = Label(top, text="This is toplevel window")
    lab_2.pack()

    top.mainloop()

lab_1 = Label(root, text="This is root window")
btn = Button(root, text="click here to open another window", command=topwin)

lab_1.pack()
btn.pack()

root.mainloop()