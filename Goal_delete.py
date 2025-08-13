from tkinter import *
import sqlite3
import tkinter.messagebox as msg
from tkinter import ttk


window=Tk()
window.geometry('300x300')
window.title('Goal Delete')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/careerimage1.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=0)


topframe=Frame(window,width=1000,height=50,bg='#2c2c2e')
topframe.pack(side=TOP)

titlelabel=Label(topframe,text="Delete Page",font=('arial',14,'bold'),fg='white',bg='#2c2c2e')
titlelabel.place(x=80,y=10)

deletebox=IntVar()
deletebox.set('')

id_label=Label(window,text="ID:",font=('arial',13),fg='white',bg='#0c102e')
id_label.place(x=50,y=95)
id_textbox=Entry(window,width=15,font=('arial',13),textvariable=deletebox)
id_textbox.place(x=90,y=95)


def delete():
    dlt_id = id_textbox.get()
    try:
        conn=sqlite3.connect('student.db')
        cursor=conn.cursor()
        cursor.execute("DELETE FROM Goal_datas WHERE id=?", (dlt_id,))
        conn.commit()
        if cursor.rowcount > 0:
            msg.showinfo('Confirmation', 'Data deleted successfully', icon='info')
        else:
            msg.showinfo('Error', 'No matching data found', icon='warning')
        # Clear the entry field after deletion
        id_textbox.delete(0, END)
    except Exception as e:
        print("Error:", e)
    


delete_btn=Button(window,text='Delete',width=10,font=('arial',13,'bold'),fg='black',bg='red',command=delete)
delete_btn.place(x=110,y=140)

downframe=Frame(window,width=1000,height=50,bg='#2c2c2e')
downframe.pack(side=BOTTOM)

def back():
    window.destroy()
    import Goal_setting
    
back_btn=Button(downframe,text='Back',font=('arial',13,'bold'),fg='white',bg='#2c2c2e',command=back)
back_btn.place(x=10,y=8)








window.mainloop()
