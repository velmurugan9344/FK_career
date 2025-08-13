from tkinter import *
import sqlite3
import tkinter as tk
import tkinter.messagebox as msg
from tkinter import ttk


window=Tk()
window.geometry('1000x600')
window.title('Goal Setting')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/careerimage1.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=0)

conn=sqlite3.connect('student.db')
cursor=conn.cursor()
cursor.execute("""create table if not exists 'Goal_datas'(Id INTEGER PRIMARY KEY AUTOINCREMENT,Title text,Description text,Start_date text,End_date text,Priority text) """)
conn.commit()

topframe=Frame(window,width=1000,height=55,bg='black')
topframe.pack(side=TOP)

titlelabel=Label(topframe,text="Goal Setting Page",font=('arial',20,'italic'),fg='white',bg='black')
titlelabel.place(x=390,y=10)

title=StringVar()
title.set('')
desc=StringVar()
desc.set('')
start_date=StringVar()
start_date.set('')
end_date=StringVar()
end_date.set('')
priority=StringVar()
priority.set('')



midframe=tk.LabelFrame(window,width=400,height=495,bg='black',bd=15,relief=tk.SUNKEN)
midframe.place(x=0,y=55)

goal_label=Label(midframe,text="Goal Title:",font=('arial',14),fg='white',bg='black')
goal_label.place(x=25,y=15)
goaltextbox=Entry(midframe,width=20,font=('arial',14),textvariable=title,bd=4)
goaltextbox.place(x=125,y=15)

desc_label=Label(midframe,text="Description:",font=('arial',14),fg='white',bg='black')
desc_label.place(x=10,y=65)
desctextbox=Entry(midframe,width=20,font=('arial',14),textvariable=desc,bd=4)
desctextbox.place(x=125,y=65)

stdate_label=Label(midframe,text="Start Date:",font=('arial',14),fg='white',bg='black')
stdate_label.place(x=22,y=115)
stdate_textbox=Entry(midframe,width=20,font=('arial',14),textvariable=start_date,bd=4)
stdate_textbox.place(x=125,y=115)

enddate_label=Label(midframe,text="End Date:",font=('arial',14),fg='white',bg='black')
enddate_label.place(x=27,y=165)
enddate_textbox=Entry(midframe,width=20,font=('arial',14),textvariable=end_date,bd=4)
enddate_textbox.place(x=125,y=165)

priority_label=Label(midframe,text="Priority:",font=('arial',14),fg='white',bg='black')
priority_label.place(x=47,y=215)
priority_combobox=ttk.Combobox(midframe,width=19,font=('arial',14),values=["Low","Medium","High"],textvariable=priority)
priority_combobox.place(x=125,y=215)


def add():
    if not title.get() or not desc.get() or not start_date.get() or not end_date.get() or not priority.get():
        msg.showerror("warning", "All fields must be filled",icon='warning')
    else:
        conn=sqlite3.connect('student.db')
        cursor=conn.cursor()
        
        cursor.execute("""INSERT INTO Goal_datas (Title, Description, Start_date, End_date, Priority) VALUES (?, ?, ?, ?, ?)""",
                        (str(title.get()), str(desc.get()), str(start_date.get()), str(end_date.get()), str(priority.get())))
        conn.commit()
        msg.showinfo("Confirmation", "New goal is added", icon="info")
        conn.close()

def update():
    window.destroy()
    import Goal_update
def delete():
    window.destroy()
    import Goal_delete
def view():
    cenframe=Frame(window,width=512,height=410,bg='orange')
    cenframe.place(x=490,y=87)
    tv=ttk.Treeview(window,column=('Id','Title','Description','start Date','End Date','Priority'),height=18)
    tv.heading('#1',text='Id')
    tv.heading('#2',text='Title')
    tv.heading('#3',text='Description')
    tv.heading('#4',text='Start Date')
    tv.heading('#5',text='End Date')
    tv.heading('#6',text='Priority')


    tv.column('#0',width=0,stretch=NO)
    tv.column('#1',width=30)
    tv.column('#2',width=60)
    tv.column('#3',width=130)
    tv.column('#4',width=100)
    tv.column('#5',width=100)
    tv.column('#6',width=70)
    tv.place(x=500,y=100)

    conn=sqlite3.connect('student.db')
    cursor=conn.cursor()
    cursor.execute(""" select*from 'Goal_datas' """)
    data=cursor.fetchall()
    for i in data:
        tv.insert("","end",values=i)
    conn.commit()
    
add_btn=Button(window,text='Add ',width=14,font=('arial',13,'bold'),fg='black',bg='green',command=add,bd=4)
add_btn.place(x=205,y=335)

update_btn=Button(window,text='Edit',width=14,font=('arial',13,'bold'),fg='black',bg='skyblue',command=update,bd=4)
update_btn.place(x=205,y=385)

delete_btn=Button(window,text='Delete',width=14,font=('arial',13,'bold'),fg='black',bg='red',command=delete,bd=4)
delete_btn.place(x=205,y=435)

view_btn=Button(window,text='View',width=14,font=('arial',13,'bold'),fg='black',bg='yellow',command=view,bd=4)
view_btn.place(x=205,y=485)

downframe=Frame(window,width=1000,height=50,bg='black')
downframe.pack(side=BOTTOM)

def next():
    window.destroy()
    import Skill_tracking
    
next_btn=Button(downframe,text='Next >>',font=('arial',13,'bold'),fg='white',bg='black',command=next)
next_btn.place(x=900,y=8)























window.mainloop()

