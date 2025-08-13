from tkinter import*
import sqlite3
import tkinter as tk
import tkinter.messagebox as msg


window=Tk()
window.geometry('700x500')
window.title('Login page')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

reg_image=PhotoImage(file='images/careerlogin.png')
bg_label=Label(window,image=reg_image)
bg_label.place(x=0,y=50)


head_frame=Frame(window,width=700,height=50,bg='black')
head_frame.pack(side=TOP)

titlelabel=Label(head_frame,text="FK Career Development-Login Page !!!",font=('arial',18,'italic'),fg='white',bg='black')
titlelabel.place(x=140,y=7)

email=StringVar()
email.set('')
password=StringVar()
password.set('')

frame=tk.LabelFrame(window,width=420,height=305,bg='black',bd=15,relief=tk.SUNKEN)
frame.place(x=260,y=130)

headinglabel=Label(frame,text='Sign In',font=('arial',20,'bold'),fg='orange',bg='black')
headinglabel.place(x=155,y=13)

emaillabel=Label(frame,text='Email :',font=('arial',15,'bold'),fg='white',bg='black')
emaillabel.place(x=72,y=90)

email_textbox=Entry(frame,width=25,bd=4,font=('arial',13),textvariable=email)
email_textbox.place(x=153,y=90)

password_label=Label(frame,text='Password :',font=('arial',15,'bold'),fg='white',bg='black')
password_label.place(x=30,y=140)

password_textbox=Entry(frame,width=25,bd=4,font=('arial',13),textvariable=password)
password_textbox.place(x=155,y=140)

not_account_label=Label(frame,text="Don't have an account? ",font=('arial',13),fg='orange',bg='black')
not_account_label.place(x=68,y=250)

def signin():
    if email_textbox.get()=="" or password_textbox.get()=="":
        msg.showinfo("Warning","All Fields are required so must to fill",icon="warning")
    else:
        conn=sqlite3.connect('student.db')
        cursor=conn.cursor()
        cursor.execute("""select * from 'student details' where email=? and password=? """
                               ,(email_textbox.get(),password_textbox.get()))
        if cursor.fetchone():
            msg.showinfo('Confirmation', 'Login successfully', icon='info')
            window.destroy()
            import Goal_setting
        else:
            msg.showinfo('Error', 'Data daes not matched', icon='error')
            conn.close()
            
        

signin_btn=Button(frame,text='Sign In',width=15,font=('arial',13,'bold'),fg='black',cursor="hand2",bg='skyblue',bd=3,command=signin)
signin_btn.place(x=200,y=195)


def signup():
    window.destroy()
    import Register
    
        

signup_btn=Button(frame,text='Sign Up',bd=0,font=('arial',11,'bold'),fg='skyblue',cursor="hand2",bg='black',command=signup)
signup_btn.place(x=241,y=249)










window.mainloop()
