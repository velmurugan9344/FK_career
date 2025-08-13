from tkinter import *
import sqlite3
import tkinter.messagebox as msg
from tkinter import ttk


window=Tk()
window.geometry('600x550')
window.title('Goal Setting')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/careerimage1.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=0)

topframe=Frame(window,width=600,height=50,bg='#2c2c2e')
topframe.pack(side=TOP)

titlelabel=Label(window,text="Goal update",font=('arial',20),fg='white',bg='#2c2c2e')
titlelabel.place(x=230,y=5)

st_id=IntVar()
st_id.set('')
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


id_label=Label(window,text="ID:",font=('arial',15),fg='white',bg='#0c102e')
id_label.place(x=130,y=100)
id_textbox=Entry(window,width=15,font=('arial',15),textvariable=st_id)
id_textbox.place(x=180,y=100)

goal_label=Label(window,text="Goal Title:",font=('arial',15),fg='white',bg='#0c102e')
goal_label.place(x=65,y=150)
goaltextbox=Entry(window,width=25,font=('arial',15),textvariable=title)
goaltextbox.place(x=180,y=150)

desc_label=Label(window,text="Description:",font=('arial',15),fg='white',bg='#0c102e')
desc_label.place(x=55,y=200)
desctextbox=Entry(window,width=25,font=('arial',15),textvariable=desc)
desctextbox.place(x=180,y=200)

stdate_label=Label(window,text="Start Date:",font=('arial',15),fg='white',bg='#0c102e')
stdate_label.place(x=60,y=250)
stdate_textbox=Entry(window,width=25,font=('arial',15),textvariable=start_date)
stdate_textbox.place(x=180,y=250)

enddate_label=Label(window,text="End Date:",font=('arial',15),fg='white',bg='#0c102e')
enddate_label.place(x=70,y=300)
enddate_textbox=Entry(window,width=25,font=('arial',15),textvariable=end_date)
enddate_textbox.place(x=180,y=300)

priority_label=Label(window,text="Priority:",font=('arial',15),fg='white',bg='#0c102e')
priority_label.place(x=90,y=350)
priority_combobox=ttk.Combobox(window,width=24,font=('arial',15),values=["Low","Medium","High"],textvariable=priority)
priority_combobox.place(x=180,y=350)


def update():
    student_id =id_textbox.get()
    title =goaltextbox.get()
    description =desctextbox.get()
    start = stdate_textbox.get()
    end = enddate_textbox.get()
    priority =priority_combobox.get()

        # Check for empty values
    if not student_id or not title or not description or not start or not end or not priority:
        msg.showinfo('Error',"Empty data shouls not be update",icon='warning')
    else:
        try:
            # Execute the update query
            conn=sqlite3.connect('student.db')
            cursor=conn.cursor()
            cursor.execute(
                """UPDATE Goal_datas
                   SET Title = ?, Description = ?, Start_date = ?, End_date = ?, Priority = ?
                   WHERE id = ?""",
                (title, description,start,end, priority,student_id)
            )
            
            conn.commit()
            msg.showinfo("Confirmation", "Data updated successfully", icon="info")
            # Fetch the updated data
            cursor.execute("SELECT * FROM Goal_datas WHERE id = ?", (student_id,))
            updated_data = cursor.fetchone()
            if updated_data:
                print("Updated Data:", updated_data)
                window.destroy()
                import Goal_setting
                #msg.showinfo("Updated Data", f"Updated Data: {updated_data}", icon="info")
            else:
                print(f"Failed to fetch updated data for id = {student_id}")
                msg.showerror("Fetch Error", f"Failed to fetch updated data for id = {student_id}")
        except sqlite3.Error as e:
            print(f"An error occurred: {e}")
            msg.showerror("Database Error", f"An error occurred: {e}")
        finally:
            conn.close()
def back():
    window.destroy()
    import Goal_setting


update_btn=Button(window,width=10,text='Update',font=('arial',15,'bold'),fg='black',bg='green',command=update)
update_btn.place(x=250,y=400)


downframe=Frame(window,width=600,height=50,bg='#2c2c2e')
downframe.pack(side=BOTTOM)

back_btn=Button(downframe,width=10,text='Back',font=('arial',13,'bold'),fg='white',bg='#2c2c2e',command=back)
back_btn.place(x=50,y=8)















window.mainloop()
