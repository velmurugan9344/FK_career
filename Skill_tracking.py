from tkinter import *
import sqlite3
import tkinter as tk
import tkinter.messagebox as msg
from tkinter import ttk


window=Tk()
window.geometry('1000x730')
window.title('Skill Tracking')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/careerimage3.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=65)

topframe=Frame(window,width=1000,height=65,bg='black')
topframe.pack(side=TOP)


titlelabel=Label(topframe,text="Skill tracking-Page",font=('arial',20,'italic'),fg='white',bg='black')
titlelabel.place(x=390,y=10)

conn=sqlite3.connect('student.db')
cursor=conn.cursor()
cursor.execute("""create table if not exists 'skill_tracking'(Id INTEGER PRIMARY KEY AUTOINCREMENT,Skill_name text,Current_level text,Target_level text,
                Milestones text,Resources text,Start_date text,Target_date text,Progress text)""")
conn.commit()


skill=StringVar()
skill.set("")
current=StringVar()
current.set("")
target=StringVar()
target.set("")
milestones=StringVar()
milestones.set("")
resources=StringVar()
resources.set("")
stdate=StringVar()
stdate.set("")
targetdate=StringVar()
targetdate.set("")
progress=StringVar()
progress.set("")

midframe=tk.LabelFrame(window,width=865,height=290,bg='black',bd=15,relief=tk.SUNKEN)
midframe.place(x=70,y=80)

skill_label=Label(midframe,text="Skill name :",font=('arial',14),fg='white',bg='black')
skill_label.place(x=40,y=20)
skilltextbox=Entry(midframe,width=21,font=('arial',14),textvariable=skill)
skilltextbox.place(x=170,y=20)

current_label=Label(midframe,text="Current level :",font=('arial',14),fg='white',bg='black')
current_label.place(x=20,y=70)
current_combobox=ttk.Combobox(midframe,width=19,font=('arial',14),values=["Low","Medium","High"],textvariable=current)
current_combobox.place(x=170,y=70)

target_label=Label(midframe,text="Target level :",font=('arial',14),fg='white',bg='black')
target_label.place(x=28,y=120)
target_combobox=ttk.Combobox(midframe,width=19,font=('arial',14),values=["Low","Medium","High"],textvariable=target)
target_combobox.place(x=170,y=120)

milestones_label=Label(midframe,text="Milestones :",font=('arial',14),fg='white',bg='black')
milestones_label.place(x=35,y=170)
milestones_textbox=Entry(midframe,width=21,font=('arial',14),textvariable=milestones)
milestones_textbox.place(x=170,y=170)

resources_label=Label(midframe,text="Resources :",font=('arial',14),fg='white',bg='black')
resources_label.place(x=35,y=220)
resources_textbox=Entry(midframe,width=21,font=('arial',14),textvariable=resources)
resources_textbox.place(x=170,y=220)

stdate_label=Label(midframe,text="Start Date :",font=('arial',14),fg='white',bg='black')
stdate_label.place(x=460,y=20)
stdate_textbox=Entry(midframe,width=21,font=('arial',14),textvariable=stdate)
stdate_textbox.place(x=578,y=20)

targetdate_label=Label(midframe,text="Target Date :",font=('arial',14),fg='white',bg='black')
targetdate_label.place(x=445,y=70)
targetdate_textbox=Entry(midframe,width=21,font=('arial',14),textvariable=targetdate)
targetdate_textbox.place(x=578,y=70)

progress_label=Label(midframe,text="Progress :",font=('arial',14),fg='white',bg='black')
progress_label.place(x=468,y=120)
progress_textbox=Entry(midframe,width=21,font=('arial',14),textvariable=progress)
progress_textbox.place(x=578,y=120)

def save():
        if skill.get() == "" or current.get()=="" or target.get()=="" or milestones.get()=="" or resources.get()=="" or stdate.get()=="" or targetdate.get()=="" or progress.get()=="":
                msg.showinfo("Error","All Fields are required",icon="warning")
        else:
                conn=sqlite3.connect('student.db')
                cursor=conn.cursor()
                
                cursor.execute("""INSERT INTO skill_tracking (Skill_name,Current_level,Target_level,Milestones,Resources,Start_date,Target_date,Progress)
                                VALUES (?, ?, ?, ?, ?,?,?,?)""",(str(skill.get()), str(current.get()), str(target.get()), str(milestones.get()), str(resources.get()),
                                                                  str(stdate.get()), str(targetdate.get()), str(progress.get())))
                if cursor.rowcount>0:
                    msg.showinfo("Confirmation", "Saved sucessfully", icon="info")
                else:
                    msg.showinfo("Error", "No Data inserted", icon="warning")
                conn.commit()
                conn.close()




def view():
        treeframe=tk.LabelFrame(window,width=1000,height=298,bg='orange',bd=10,relief=tk.SUNKEN)
        treeframe.place(x=0,y=378)
        tv=ttk.Treeview(window,column=('Id','skill name','current-Level','Target-Level','Milestones','Resources','Start-date','Target-date','Progress'),height=13)
        tv.heading('#1',text='Id')
        tv.heading('#2',text='skill name')
        tv.heading('#3',text='current-Level')
        tv.heading('#4',text='Target-Level')
        tv.heading('#5',text='Milestones')
        tv.heading('#6',text='Resources')
        tv.heading('#7',text='Start-date')
        tv.heading('#8',text='Target-date')
        tv.heading('#9',text='Progress')


        tv.column('#0',width=0,stretch=NO)
        tv.column('#1',width=30)
        tv.column('#2',width=140)
        tv.column('#3',width=80)
        tv.column('#4',width=80)
        tv.column('#5',width=150)
        tv.column('#6',width=150)
        tv.column('#7',width=80)
        tv.column('#8',width=80)
        tv.column('#9',width=200)
        tv.place(x=5,y=385)

        conn=sqlite3.connect('student.db')
        cursor=conn.cursor()
        cursor.execute(""" select*from 'skill_tracking' """)
        data=cursor.fetchall()
        for i in data:
                tv.insert("","end",values=i)
                conn.commit()



def back():
    window.destroy()
    import Goal_setting

def next():
    window.destroy()
    import Resume_building

save_btn=Button(midframe,text='Save',width=10,font=('arial',14,'bold'),fg='black',bg='green',command=save)
save_btn.place(x=640,y=163)

view_btn=Button(midframe,text='View',width=10,font=('arial',14,'bold'),fg='black',bg='blue',command=view)
view_btn.place(x=640,y=213)



downframe=Frame(window,width=1000,height=50,bg='black')
downframe.pack(side=BOTTOM)

previous_btn=Button(downframe,text='<< Back',font=('arial',13,'bold'),fg='white',bg='black',bd=2,command=back)
previous_btn.place(x=750,y=10)

next_btn=Button(downframe,text='Next >>',font=('arial',13,'bold'),fg='white',bg='black',bd=2,command=next)
next_btn.place(x=890,y=10)






















