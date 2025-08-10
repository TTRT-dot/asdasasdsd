from tkinter import *
from tkinter import messagebox
from PIL import ImageTK,Image

#Setting up window
root=Tk()
root.geometry("650x400")
root.configure(bg="light blue")
root.title("Denomination Counter")

#Adding Image and labels to root window
upload = Image.open("app_img.jpg")
#Resize the Image using resize() method
upload= upload.resize((300,300))
image=ImageTK.PhotoImage(upload)
label=Label(root,image=image,bg='light blue')
label.place(x=180,y=20)

label1 = Label(root,text="Hey User! Welcome to the cash note denomination counter application",bg="Light Blue")
label1.place(relx=0.5,y=340,anchor=CENTER)

#Function tp display a message box and proceed if OK is clicked
def msg():
    MsgBox=messagebox.showinfo(
        "Alert","Do you want to calculate the denomination count"
    )
    if MsgBox=='ok':
        topwin()



button1=Button(root,text="Lets get started",command=msg,bg='brown',fg='white')

def topwin():
    top=Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg="Light Grey")
    top.geometry("650x350+50+50")


    label= Label(top,text="Enter the total amount",bg="Light Gray")
    entry = Entry(top)
    lbl=Label(top,text="Here are the number of notes for each denomination")