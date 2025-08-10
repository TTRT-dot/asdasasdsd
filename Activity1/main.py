from tkinter import *

root = Tk()
root.geometry("600x500")
root.title("Main")

#Function to open new (Top level window)
def topwin():
    #Setting up the window
    top=Toplevel()
    top.geometry("400x300")
    top.title("TopLevel Window")
    #Adding a label widget to Top window
    l2 = Label(top,text="This is toplevel window")
    l2.pack()

    top.mainloop()


l= Label(root,text="This is Root Window")
btn= Button(root,text="Click here to open another window",command=topwin)


#Arranging widgets
l.pack()
btn.pack()

root.mainloop()