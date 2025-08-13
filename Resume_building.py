from tkinter import *
import sqlite3
import tkinter.messagebox as msg
from tkinter import ttk
from tkinter import filedialog


window=Tk()
window.geometry('1000x725')
window.title('Resume Building')

icon=PhotoImage(file='images/careericon.png')
window.iconphoto(False,icon)

img=PhotoImage(file='images/resume.png')
bg_label=Label(window,image=img)
bg_label.place(x=0,y=0)

headframe=Frame(window,width=1500,height=55,bd=5,bg='black')
headframe.pack(side=TOP)


titlelabel=Label(headframe,text="Resume-Building - Page",font=('arial',20,'italic'),fg='white',bg='black')
titlelabel.place(x=340,y=6)


name=StringVar()
name.set("")
address=StringVar()
address.set("")
city=StringVar()
city.set("")
email=StringVar()
email.set("")
phone=StringVar()
phone.set("")
linkedin=StringVar()
linkedin.set("")
profsummary=StringVar()
profsummary.set("")
job=StringVar()
job.set("")
company=StringVar()
company.set("")
location=StringVar()
location.set("")
stdate=StringVar()
stdate.set("")
enddate=StringVar()
enddate.set("")
responsi=StringVar()
responsi.set("")
degree=StringVar()
degree.set("")
university=StringVar()
university.set("")
education=StringVar()
education.set("")
skills=StringVar()
skills.set("")
certification=StringVar()
certification.set("")
projects=StringVar()
projects.set("")
experience=StringVar()
experience.set("")
language=StringVar()
language.set("")
intrest=StringVar()
intrest.set("")

name_label=Label(window,text="Name :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
name_label.place(x=129,y=75)
name_textbox=Entry(window,width=21,font=('arial',14),textvariable=name,bd=4)
name_textbox.place(x=210,y=75)

address_label=Label(window,text="Address :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
address_label.place(x=103,y=125)
address_textbox=Entry(window,width=21,font=('arial',14),textvariable=address,bd=4)
address_textbox.place(x=210,y=125)

city_label=Label(window,text="City,State,Zip :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
city_label.place(x=60,y=175)
city_textbox=Entry(window,width=21,font=('arial',14),textvariable=city,bd=4)
city_textbox.place(x=210,y=175)

email_label=Label(window,text="Email :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
email_label.place(x=131,y=225)
email_textbox=Entry(window,width=21,font=('arial',14),textvariable=email,bd=4)
email_textbox.place(x=210,y=225)

phone_label=Label(window,text="Phone :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
phone_label.place(x=120,y=275)
phone_textbox=Entry(window,width=21,font=('arial',14),textvariable=phone,bd=4)
phone_textbox.place(x=210,y=275)

linkedin_label=Label(window,text="LinkedIn :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
linkedin_label.place(x=100,y=325)
linkedin_textbox=Entry(window,width=21,font=('arial',14),textvariable=linkedin,bd=4)
linkedin_textbox.place(x=210,y=325)

profsummary_label=Label(window,text="Profile summary :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
profsummary_label.place(x=30,y=375)
profsummary_textbox=Entry(window,width=21,font=('arial',14),textvariable=profsummary,bd=4)
profsummary_textbox.place(x=210,y=375)

job_label=Label(window,text="Job Title :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
job_label.place(x=101,y=425)
job_textbox=Entry(window,width=21,font=('arial',14),textvariable=job,bd=4)
job_textbox.place(x=210,y=425)

company_label=Label(window,text="Company name :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
company_label.place(x=36,y=475)
company_textbox=Entry(window,width=21,font=('arial',14),textvariable=company,bd=4)
company_textbox.place(x=210,y=475)

location_label=Label(window,text="Location :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
location_label.place(x=101,y=525)
location_textbox=Entry(window,width=21,font=('arial',14),textvariable=location,bd=4)
location_textbox.place(x=210,y=525)

jobstdate_label=Label(window,text="Job start-date :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
jobstdate_label.place(x=55,y=575)
jobstdate_textbox=Entry(window,width=21,font=('arial',14),textvariable=stdate,bd=4)
jobstdate_textbox.place(x=210,y=575)

jobend_date_label=Label(window,text="Job End-date :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
jobend_date_label.place(x=60,y=625)
jobend_date_textbox=Entry(window,width=21,font=('arial',14),textvariable=enddate,bd=4)
jobend_date_textbox.place(x=210,y=625)
###############################################################################################
responsi_label=Label(window,text="Responsibilities :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
responsi_label.place(x=525,y=75)
responsi_textbox=Entry(window,width=21,font=('arial',14),textvariable=responsi,bd=4)
responsi_textbox.place(x=701,y=75)

degree_label=Label(window,text="Degree :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
degree_label.place(x=605,y=125)
degree_textbox=Entry(window,width=21,font=('arial',14),textvariable=degree,bd=4)
degree_textbox.place(x=701,y=125)

university_label=Label(window,text="University name :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
university_label.place(x=523,y=175)
university_textbox=Entry(window,width=21,font=('arial',14),textvariable=university,bd=4)
university_textbox.place(x=701,y=175)

education_label=Label(window,text="Education location :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
education_label.place(x=500,y=225)
education_textbox=Entry(window,width=21,font=('arial',14),textvariable=education,bd=4)
education_textbox.place(x=701,y=225)

skills_label=Label(window,text="Skills :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
skills_label.place(x=621,y=275)
skills_textbox=Entry(window,width=21,font=('arial',14),textvariable=skills,bd=4)
skills_textbox.place(x=701,y=275)

certification_label=Label(window,text="Certifications :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
certification_label.place(x=548,y=325)
certification_textbox=Entry(window,width=21,font=('arial',14),textvariable=certification,bd=4)
certification_textbox.place(x=701,y=325)

projects_label=Label(window,text="Projects :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
projects_label.place(x=595,y=375)
projects_textbox=Entry(window,width=21,font=('arial',14),textvariable=projects,bd=4)
projects_textbox.place(x=701,y=375)

experience_label=Label(window,text="Volunteer Experience :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
experience_label.place(x=473,y=425)
experience_textbox=Entry(window,width=21,font=('arial',14),textvariable=experience,bd=4)
experience_textbox.place(x=701,y=425)


language_label=Label(window,text="Language :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
language_label.place(x=580,y=475)
language_textbox=Entry(window,width=21,font=('arial',14),textvariable=language,bd=4)
language_textbox.place(x=701,y=475)

intrest_label=Label(window,text="Intrests :",font=('arial',14,'bold'),fg='black',bg='#a9adb0')
intrest_label.place(x=603,y=525)
intrest_textbox=Entry(window,width=21,font=('arial',14),textvariable=intrest,bd=4)
intrest_textbox.place(x=701,y=525)


def generate():
    name=name_textbox.get()
    address=address_textbox.get()
    city=city_textbox.get()
    email=email_textbox.get()
    phone=phone_textbox.get()
    linkedin=linkedin_textbox.get()
    profsummary=profsummary_textbox.get()
    job=job_textbox.get()
    company=company_textbox.get()
    location=location_textbox.get()
    jobstart=jobstdate_textbox.get()
    jobend=jobend_date_textbox.get()
    responsibilities=responsi_textbox.get()
    degree=degree_textbox.get()
    university=university_textbox.get()
    education=education_textbox.get()
    skills=skills_textbox.get()
    projects=projects_textbox.get()
    experience=experience_textbox.get()
    language=language_textbox.get()
    intrest=intrest_textbox.get()
    if not name or not address or not city or not email or not phone or not linkedin or not profsummary or not job or not company or not location or not jobstart or not jobend or not responsibilities or not university or not education or not skills or not projects or not experience or not language or not intrest:
        msg.showinfo("Confirmation","All fields are required",icon="warning")
    else:
        
        resume_text=f"""
              Name: {name}
              
              Address: {address}


              
              City,state,zip: {city}
              
              Email: {email}
              
              Phone: {phone}
              
              linkedin: {linkedin}
              
              Profile summary: {profsummary}
              
              Job title: {job}
              
              Company name: {company}
              
              Location: {location}
              
              Start-date: {jobstart}
              
              End-date: {jobend}
              
              Responsible: {responsibilities}
              
              Degree: {degree}
              
              University name: {university}
              
              Education location: {education}
              
              Skills: {skills}


              
              Certification: {certification}


              
              Projects: {projects}



              
              Experience: {experience}
              
              Language: {language}
              
              Intrest: {intrest}
              
              """
        msg.showinfo("Generate sucessfully",resume_text)
        print(resume_text)
        return resume_text


    
def download():
    name=name_textbox.get()
    address=address_textbox.get()
    city=city_textbox.get()
    email=email_textbox.get()
    phone=phone_textbox.get()
    linkedin=linkedin_textbox.get()
    profsummary=profsummary_textbox.get()
    job=job_textbox.get()
    company=company_textbox.get()
    location=location_textbox.get()
    jobstart=jobstdate_textbox.get()
    jobend=jobend_date_textbox.get()
    responsibilities=responsi_textbox.get()
    degree=degree_textbox.get()
    university=university_textbox.get()
    education=education_textbox.get()
    skills=skills_textbox.get()
    projects=projects_textbox.get()
    experience=experience_textbox.get()
    language=language_textbox.get()
    intrest=intrest_textbox.get()
    if not name or not address or not city or not email or not phone or not linkedin or not profsummary or not job or not company or not location or not jobstart or not jobend or not responsibilities or not university or not education or not skills or not projects or not experience or not language or not intrest:
        msg.showinfo("Confirmation","Empty data cannot generate anything",icon="warning")
    else:
        resume_text=generate()
        file_path=filedialog.asksaveasfilename(defaultextension="*.txt",filetypes=[("Text files","*txt"),("All files","*.")])
        if file_path:
            with open(file_path,"w")as file:
                file.write(resume_text)
            msg.showinfo("Download sucessfully",f"File is saved to{file_path}")
            


generate_btn=Button(window,text='Generate',width=15,font=('arial',13,'bold'),fg='black',bg='green',command=generate)
generate_btn.place(x=740,y=576)

download_btn=Button(window,text='Download',width=15,font=('arial',13,'bold'),fg='black',bg='blue',command=download)
download_btn.place(x=740,y=620)


def back():
    window.destroy()
    import Skill_tracking

def next():
    window.destroy()
    import Job_searching

downframe=Frame(window,width=1000,height=50,bg='black')
downframe.pack(side=BOTTOM)

previous_btn=Button(downframe,text='<< Back',font=('arial',13,'bold'),fg='white',bg='black',bd=2,command=back)
previous_btn.place(x=750,y=10)

next_btn=Button(downframe,text='Next >>',font=('arial',13,'bold'),fg='white',bg='black',bd=2,command=next)
next_btn.place(x=890,y=10)

window.mainloop()













