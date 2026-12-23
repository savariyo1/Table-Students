import tkinter as tk
import tkinter.messagebox as msg
import tkinter.ttk as ttk

window= tk.Tk()
window.title("Student Tittle")
window.geometry("700x500")

num=0

def inputValue():
    global num
    inputName=entry_name.get()
    inputGrade=cbb_grade.get()
    inputScore=int(spin_score.get())

    if inputName!="" and inputGrade !="" and inputScore !="":
        num+=1
        if inputScore >= 90:
            grading = "A"
        elif inputScore >= 80:
            grading = "B"
        else:
            grading = "C"

        #insert to table
        table.insert("","end", values=(num,inputName,inputGrade,inputScore,grading))
        msg.showinfo("Succes","Data Submitted")
    else:
        msg.showwarning("Warning","Please Fill all the fields")

def clearData():
    selected= table.selection()

    if selected:
        for row in selected:
            table.delete(row)
        msg.showinfo("Sucess","Data Succesfully Deleted")
    else:
        msg.showwarning("Warning","Please Select data to delete")










lbl_title= tk.Label (window, text="Students Data")
frame= tk.Frame(window)

#name
lbl_name= tk.Label(frame, text="Name")
entry_name=tk.Entry(frame, width=30)

#grade
lbl_grade= tk.Label(frame, text="Grade")
cbb_grade= ttk.Combobox(frame, width=26,values=["VII","VIII","IX","X","XI","XII"])
cbb_grade.current(0)

#score
lbl_score= tk.Label(frame,text="Exam Score")
spin_score= tk.Spinbox(frame, from_=70, to=100, width=10)

#button
btn= tk.Button(window, text="Input Data", padx=10,pady=10, bg="Light Blue", command=inputValue)

#table
table=ttk.Treeview(window, columns=("No", "Name",'Grade', "Score","Grading"), show= "headings", height=10)

#heading
table.heading("No", text="No")
table.heading("Name", text="Name")
table.heading("Grade", text="Grade")
table.heading("Score", text="Score")
table.heading("Grading", text="Grading")

#set column
table.column("No", width=50, anchor="center")
table.column("Name", width=200)
table.column("Grade", width=100, anchor="center")
table.column("Score", width=50, anchor="center")

#delete button
btndlt= tk.Button(window,text="Delete Selected", padx=10,pady=10,bg="light coral",command=clearData)


#pack
lbl_title.pack()
frame.pack()
btn.pack()
table.pack(padx=10,pady=10,expand=True)
btndlt.pack(pady=10)

#grid
lbl_name.grid(row=1,column=1,sticky="w", padx=5,pady=5)
entry_name.grid(row=1,column=2,sticky="w", pady=5,padx=5)
lbl_grade.grid(row=2,column=1,sticky="w", pady=5,padx=5)
cbb_grade.grid(row=2,column=2,sticky="w", pady=5,padx=5)
lbl_score.grid(row=3,column=1,sticky="w", pady=5,padx=5)
spin_score.grid(row=3,column=2,sticky="w", pady=5,padx=5)


window.mainloop()