from tkinter import *
import tkinter as tk
import sqlite3
import tkinter.messagebox as msg
from tkinter import ttk
from tkinter import filedialog
import os


window=Tk()
window.geometry('1200x725')
window.title('Job Searching')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/careerimage4.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=59)


upload=StringVar()
upload.set('')
keyword=StringVar()
keyword.set('')
location=StringVar()
location.set('')
company=StringVar()
company.set('')
experience=StringVar()
experience.set('')
salary=StringVar()
salary.set('')


topframe=Frame(window,width=1200,height=60,bg='black')
topframe.pack(side=TOP)

titlelabel=Label(topframe,text="Job Applying - Page",font=('arial',25,'bold'),fg='white',bg='black')
titlelabel.place(x=390,y=5)
#####################################################################################################
midframe=Frame(window,width=630,height=590,bg='#38383b',bd=10,relief=tk.SUNKEN)
midframe.place(x=540,y=70)

resume_label=Label(midframe,text="Upload Resume :",font=('arial',12,'bold'),fg='white',bg='#38383b')
resume_label.place(x=42,y=20)
resume_textbox=Entry(midframe,width=22,font=('arial',12),textvariable=upload,bd=4)
resume_textbox.place(x=190,y=20)

def choose():
    file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf"), ("Word documents", "*.docx")])
    if file_path:
        resume_textbox.delete(0, tk.END)
        resume_textbox.insert(0, file_path)
def view():
    file_path = resume_textbox.get()
    if file_path and os.path.isfile(file_path):
        os.startfile(file_path)  # This will open the file with the default associated application
    else:
        msg.showwarning("File Not Found", "The selected file does not exist or cannot be opened.")
    
    
choose_btn=Button(midframe,text='Choose File',bd=3,font=('arial',10,'bold'),fg='black',bg='#27e65a',command=choose)
choose_btn.place(x=410,y=20)
    
view_btn=Button(midframe,text='View resume',bd=3,font=('arial',10,'bold'),fg='black',bg='yellow',command=view)
view_btn.place(x=510,y=20)
####################################################################################################

keyword_label=Label(midframe,text="Keyword :",font=('arial',12,'bold'),fg='white',bg='#38383b')
keyword_label.place(x=95,y=63)
keyword_textbox=Entry(midframe,width=22,font=('arial',12),textvariable=keyword,bd=4)
keyword_textbox.place(x=190,y=63)

location_label=Label(midframe,text="Location :",font=('arial',12,'bold'),fg='white',bg='#38383b')
location_label.place(x=98,y=107)
location_textbox=Entry(midframe,width=22,font=('arial',12),textvariable=location,bd=4)
location_textbox.place(x=190,y=107)

company_label=Label(midframe,text="Company :",font=('arial',12,'bold'),fg='white',bg='#38383b')
company_label.place(x=90,y=151)
company_textbox=ttk.Combobox(midframe,width=21,font=('arial',12),values=['TCS','HCL','Wipro','Infosys','IBM'],textvariable=company)
company_textbox.place(x=190,y=151)

experience_label=Label(midframe,text="Experience(years) :",font=('arial',12,'bold'),fg='white',bg='#38383b')
experience_label.place(x=26,y=190)
experience_textbox=Entry(midframe,width=22,font=('arial',12),textvariable=experience,bd=4)
experience_textbox.place(x=190,y=190)

salary_label=Label(midframe,text="Expected Salary :",font=('arial',12,'bold'),fg='white',bg='#38383b')
salary_label.place(x=40,y=235)
salary_textbox=Entry(midframe,width=22,font=('arial',12),textvariable=salary,bd=4)
salary_textbox.place(x=190,y=235)


def search():
    '''keyword = keyword_textbox.get()
    location = location_textbox.get()
    company = company_textbox.get()
    experience = experience_textbox.get()
    salary = salary_textbox.get()'''
    if (keyword_textbox.get()=='' or location_textbox.get()=='' or company_textbox.get()=='' or experience_textbox.get()=='' or salary_textbox.get()==''):
        msg.showwarning("Warning","All fields are required",icon='warning')
    elif (resume_textbox.get()==''):
        msg.showinfo("warining","Resume is must for Job applying",icon='warning')

    else:
        # Dummy data for demonstration
        jobs = [
            f"{keyword_textbox.get()} Developer at {company_textbox.get()} in {location_textbox.get()}",
                
            f"Senior {keyword_textbox.get()} Engineer at {company_textbox.get()} in {location_textbox.get()}",
                
            f"Junior {keyword_textbox.get()} Analyst at {company_textbox.get()} in {location_textbox.get()}"
            ]

        jobs_listbox.delete(0, tk.END)
        for job in jobs:
            jobs_listbox.insert(tk.END, job)
    

def apply():
    selected_job=jobs_listbox.get(tk.ACTIVE)
    resume=resume_textbox.get()
    experience = experience_textbox.get()
    salary = salary_textbox.get()
    if not selected_job or not resume or not experience or not salary:
        msg.showwarning("warning","Please fill all fields and select before applying")
    else:
        msg.showinfo("Application submitted", f"Applied for: {selected_job}\nResume: {resume}\nExperience: {experience}\nSalary: {salary}\n")

search_btn=Button(midframe,text='Search',width=10,font=('arial',13,'bold'),fg='black',bg='skyblue',command=search)
search_btn.place(x=240,y=280)

apply_btn=Button(midframe,text='Apply',width=10,font=('arial',13,'bold'),fg='black',bg='blue',command=apply)
apply_btn.place(x=240,y=535)

jobs_listbox = tk.Listbox(midframe,width=80,height=12)
jobs_listbox.place(x=40,y=325)

downframe=Frame(window,width=1200,height=60,bg='black')
downframe.pack(side=BOTTOM)

def logout():
    window.destroy()
    import Register
    
logout_btn=Button(downframe,text='Logout=>',width=10,font=('arial',13,'bold'),fg='black',bg='orange',command=logout)
logout_btn.place(x=1000,y=15)

def back():
    window.destroy()
    import Resume_building
    
previous_btn=Button(downframe,text='<< Back',font=('arial',13,'bold'),fg='white',bg='black',bd=2,command=back)
previous_btn.place(x=50,y=15)

window.mainloop()



