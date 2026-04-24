import customtkinter as ctk
from tkinter import ttk, messagebox
import mysql.connector
import cv2
import os
import theme

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x750+0+0")
        self.root.title("Student Management System")
        theme.set_icon(self.root)
        theme.configure_ttk_styles(self.root)

        # Variables
        self.var_dep=ctk.StringVar()
        self.var_course=ctk.StringVar()
        self.var_year=ctk.StringVar()
        self.var_semester=ctk.StringVar()
        self.var_std_id=ctk.StringVar()
        self.var_std_name=ctk.StringVar()
        self.var_div=ctk.StringVar()
        self.var_roll=ctk.StringVar()
        self.var_gender=ctk.StringVar()
        self.var_dob=ctk.StringVar()
        self.var_email=ctk.StringVar()
        self.var_phone=ctk.StringVar()
        self.var_address=ctk.StringVar()
        self.var_teacher=ctk.StringVar()
        self.var_radio1=ctk.StringVar(value="yes")

        # Title
        title_lbl = ctk.CTkLabel(self.root, text="STUDENT MANAGEMENT SYSTEM", font=ctk.CTkFont(size=24, weight="bold"))
        title_lbl.pack(side="top", fill="x", pady=(20, 10))

        # Main Layout
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Left Frame - Forms
        left_frame = ctk.CTkFrame(main_frame)
        left_frame.place(relx=0, rely=0, relwidth=0.48, relheight=1)
        
        lbl_left_title = ctk.CTkLabel(left_frame, text="Student Details", font=ctk.CTkFont(size=18, weight="bold"))
        lbl_left_title.pack(anchor="w", pady=10, padx=10)

        form_container = ctk.CTkFrame(left_frame, fg_color="transparent")
        form_container.pack(fill="both", expand=True, padx=10)

        # -- Course Details --
        course_frame = ctk.CTkFrame(form_container)
        course_frame.pack(fill="x", pady=5, padx=5)
        
        lbl1 = ctk.CTkLabel(course_frame, text="Department:")
        lbl1.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        dep_combo = ctk.CTkComboBox(course_frame, variable=self.var_dep, values=["Select Department", "71", "91", "31", "51"], state="readonly", width=140)
        dep_combo.set("Select Department")
        dep_combo.grid(row=0, column=1, padx=5, pady=5)
        
        lbl2 = ctk.CTkLabel(course_frame, text="Course:")
        lbl2.grid(row=0, column=2, padx=10, pady=5, sticky="w")
        
        course_combo = ctk.CTkComboBox(course_frame, variable=self.var_course, values=["Select Course", "BE", "ME", "DIPL", "M.PHARM", "B.PHARM"], state="readonly", width=140)
        course_combo.set("Select Course")
        course_combo.grid(row=0, column=3, padx=5, pady=5)
        
        lbl3 = ctk.CTkLabel(course_frame, text="Year:")
        lbl3.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        
        year_combo = ctk.CTkComboBox(course_frame, variable=self.var_year, values=["Select Year", "2021-22", "2022-23", "2023-24"], state="readonly", width=140)
        year_combo.set("Select Year")
        year_combo.grid(row=1, column=1, padx=5, pady=5)
        
        lbl4 = ctk.CTkLabel(course_frame, text="Semester:")
        lbl4.grid(row=1, column=2, padx=10, pady=5, sticky="w")
        
        sem_combo = ctk.CTkComboBox(course_frame, variable=self.var_semester, values=["Select Semester", "SEM 1", "SEM 2", "SEM 3", "SEM 4", "SEM 5", "SEM 6", "SEM 7", "SEM 8"], state="readonly", width=140)
        sem_combo.set("Select Semester")
        sem_combo.grid(row=1, column=3, padx=5, pady=5)

        # -- Student Details --
        std_frame = ctk.CTkFrame(form_container)
        std_frame.pack(fill="x", pady=15, padx=5)
        
        fields = [
            ("Student ID:", self.var_std_id, "Entry"),
            ("Student Name:", self.var_std_name, "Entry"),
            ("Division:", self.var_div, "Combo", ["A", "B", "C"]),
            ("Roll No:", self.var_roll, "Entry"),
            ("Gender:", self.var_gender, "Combo", ["Male", "Female"]),
            ("DOB:", self.var_dob, "Entry"),
            ("Email:", self.var_email, "Entry"),
            ("Phone No:", self.var_phone, "Entry"),
            ("Address:", self.var_address, "Entry"),
            ("Teacher Name:", self.var_teacher, "Entry"),
        ]
        
        r, c = 0, 0
        for field in fields:
            lbl = ctk.CTkLabel(std_frame, text=field[0])
            lbl.grid(row=r, column=c, padx=5, pady=5, sticky="w")
            
            if field[2] == "Entry":
                entry = ctk.CTkEntry(std_frame, textvariable=field[1], width=140)
                entry.grid(row=r, column=c+1, padx=5, pady=5)
            elif field[2] == "Combo":
                combo = ctk.CTkComboBox(std_frame, variable=field[1], values=field[3], state="readonly", width=140)
                combo.set(field[3][0])
                combo.grid(row=r, column=c+1, padx=5, pady=5)
                
            c += 2
            if c > 2:
                c = 0
                r += 1
                
        # Radio buttons
        radio_frame = ctk.CTkFrame(form_container, fg_color="transparent")
        radio_frame.pack(fill="x", pady=5)
        
        r1 = ctk.CTkRadioButton(radio_frame, variable=self.var_radio1, text="Take Photo Sample", value="yes")
        r2 = ctk.CTkRadioButton(radio_frame, variable=self.var_radio1, text="No Photo Sample", value="no")
        r1.grid(row=0, column=0, padx=20)
        r2.grid(row=0, column=1, padx=20)

        # Buttons
        btn_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        btn_save = ctk.CTkButton(btn_frame, command=self.add_data, text="Save Data", width=100)
        btn_save.grid(row=0, column=0, padx=5, pady=5)
        
        btn_update = ctk.CTkButton(btn_frame, command=self.update_data, text="Update Data", width=100)
        btn_update.grid(row=0, column=1, padx=5, pady=5)
        
        btn_delete = ctk.CTkButton(btn_frame, command=self.delete_data, text="Delete Data", fg_color="#E74C3C", hover_color="#C0392B", width=100)
        btn_delete.grid(row=0, column=2, padx=5, pady=5)
        
        btn_reset = ctk.CTkButton(btn_frame, command=self.reset_data, text="Reset Data", fg_color="gray", hover_color="darkgray", width=100)
        btn_reset.grid(row=0, column=3, padx=5, pady=5)
        
        btn_takephoto = ctk.CTkButton(btn_frame, command=self.generate_dataset, text="Take Photo Sample")
        btn_takephoto.grid(row=1, column=0, columnspan=2, sticky="we", padx=5, pady=5)
        
        btn_updatephoto = ctk.CTkButton(btn_frame, text="Update Photo Sample", fg_color="gray", hover_color="darkgray")
        btn_updatephoto.grid(row=1, column=2, columnspan=2, sticky="we", padx=5, pady=5)

        # Right Frame - Search & Table
        right_frame = ctk.CTkFrame(main_frame)
        right_frame.place(relx=0.5, rely=0, relwidth=0.5, relheight=1)
        
        lbl_right_title = ctk.CTkLabel(right_frame, text="Student Records", font=ctk.CTkFont(size=18, weight="bold"))
        lbl_right_title.pack(anchor="w", pady=10, padx=10)
        
        # Search
        search_frame = ctk.CTkFrame(right_frame, fg_color="transparent")
        search_frame.pack(fill="x", padx=10, pady=5)
        
        lbl_search = ctk.CTkLabel(search_frame, text="Search By:")
        lbl_search.grid(row=0, column=0, padx=5)
        
        search_combo = ctk.CTkComboBox(search_frame, values=["Select", "Roll_no", "Phone_no"], state="readonly", width=120)
        search_combo.set("Select")
        search_combo.grid(row=0, column=1, padx=5)
        
        search_entry = ctk.CTkEntry(search_frame, width=120)
        search_entry.grid(row=0, column=2, padx=5)
        
        btn_search = ctk.CTkButton(search_frame, text="Search", width=80)
        btn_search.grid(row=0, column=3, padx=5)
        
        btn_show = ctk.CTkButton(search_frame, text="Show All", fg_color="gray", hover_color="darkgray", width=80)
        btn_show.grid(row=0, column=4, padx=5)
        
        # Table
        table_frame = ctk.CTkFrame(right_frame)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        
        self.student_table = ttk.Treeview(table_frame, columns=("dep","course","year","sem","id","name","div","roll","gender","dob","email","phone","address","teacher","photo"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side="bottom", fill="x")
        scroll_y.pack(side="right", fill="y")
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        
        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="StudentID")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("div",text="Division")
        self.student_table.heading("roll",text="RollNo")
        self.student_table.heading("gender",text="Gender")
        self.student_table.heading("dob",text="DOB")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("phone",text="Phone")
        self.student_table.heading("address",text="Address")
        self.student_table.heading("teacher",text="Teacher")
        self.student_table.heading("photo",text="Photo Status")
        
        self.student_table["show"] = "headings"
        for col in self.student_table["columns"]:
            self.student_table.column(col, width=100)
            
        self.student_table.pack(fill="both", expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)
        
        self.fetch_data()
        
    def add_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return

        conn = None 
        try:
            student_id = int(self.var_std_id.get()) 
            conn = mysql.connector.connect(host="localhost", username="root", password="test@123", database="face_recognizer")
            my_cursor = conn.cursor()

            my_cursor.execute("INSERT INTO student1 (dep, Course, Year, Semester, Student_id, Name, Division, roll, Gender, DOB, Email, Phone, Address, Teacher, PhotoSample) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (
            str(self.var_dep.get()),  
            self.var_course.get(),
            self.var_year.get(),
            self.var_semester.get(),    
            student_id,  
            self.var_std_name.get(),
            self.var_div.get(),
            self.var_roll.get(),
            self.var_gender.get(),
            self.var_dob.get(),
            self.var_email.get(),
            self.var_phone.get(),
            self.var_address.get(),
            self.var_teacher.get(),
            self.var_radio1.get()
        ))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Data added successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
        finally:
            if conn: conn.close()

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password='test@123', database="face_recognizer")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from student1") 
            data=my_cursor.fetchall()
            if len(data)!=0:
                self.student_table.delete(*self.student_table.get_children())                      
                for i in data:
                    self.student_table.insert("","end",values=i)
                conn.commit()
            conn.close()
        except:
            pass 

    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        if data:        
            self.var_dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_std_name.set(data[5])
            self.var_div.set(data[6])
            self.var_roll.set(data[7])
            self.var_gender.set(data[8])
            self.var_dob.set(data[9])
            self.var_email.set(data[10])
            self.var_phone.set(data[11])
            self.var_address.set(data[12])
            self.var_teacher.set(data[13])
            self.var_radio1.set(data[14])

    def update_data(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                update = messagebox.askyesnocancel("Update", "Do you want to update?")
                if update:
                    conn = mysql.connector.connect(host="localhost", username="root", password="test@123", database="face_recognizer")
                    my_cursor = conn.cursor()
                    my_cursor.execute('''
                        UPDATE student1 SET dep=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s, roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s 
                        WHERE Student_id=%s
                    ''', (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(), self.var_std_name.get(), self.var_div.get(), self.var_roll.get(), self.var_gender.get(), self.var_dob.get(), self.var_email.get(), self.var_phone.get(), self.var_address.get(), self.var_teacher.get(), self.var_radio1.get(), self.var_std_id.get()))
                    conn.commit()
                    messagebox.showinfo("Success", "Student Detail Updated")
                    self.fetch_data()
                    conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}")

    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("error","id must be required")
        else:
            try:
                delete=messagebox.askokcancel("student delete","do you want to delete this student")
                if delete:
                    conn = mysql.connector.connect(host="localhost", username="root", password="test@123", database="face_recognizer")
                    my_cursor = conn.cursor()
                    sql="delete from student1 where Student_id=%s"
                    val=(self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                    conn.commit()
                    self.fetch_data()
                    conn.close()      
                    messagebox.showinfo("delete","successfuly deleted student details")
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}")                    
                          
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("yes")
        
    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return

        conn = None
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="test@123", database="face_recognizer")
            my_cursor = conn.cursor()
            student_id = self.var_std_id.get()
            my_cursor.execute("SELECT * FROM student1 WHERE Student_id=%s", (student_id,))
            student = my_cursor.fetchone()

            if not student:
                messagebox.showerror("Error", "Student not found in the database. Please save data first.")
                return

            my_cursor.execute(
                "UPDATE student1 SET dep=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s, roll=%s, Gender=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s WHERE Student_id=%s",
                (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semester.get(), self.var_std_name.get(), self.var_div.get(), self.var_roll.get(), self.var_gender.get(), self.var_dob.get(), self.var_email.get(), self.var_phone.get(), self.var_address.get(), self.var_teacher.get(), self.var_radio1.get(), student_id)
            )
            conn.commit()

            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
            os.makedirs("data", exist_ok=True)
            cap = cv2.VideoCapture(0)
            img_id = 0

            while True:
                ret, my_frame = cap.read()
                if not ret: break
                gray_frame = cv2.cvtColor(my_frame, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5)

                for (x, y, w, h) in faces:
                    face_cropped_image = my_frame[y:y+h, x:x+w]
                    img_id += 1
                    face_resized = cv2.resize(face_cropped_image, (450, 450))
                    file_name_path = os.path.join("data", f"user.{student_id}.{img_id}.jpg")
                    cv2.imwrite(file_name_path, face_resized)
                    cv2.putText(face_resized, str(img_id), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                    cv2.imshow("Cropped Face", face_resized)

                if cv2.waitKey(1) == 13 or img_id >= 50:
                    break

            cap.release()
            cv2.destroyAllWindows()
            self.fetch_data()
            self.reset_data()
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            if conn: conn.close()

if __name__ == "__main__":
    root = ctk.CTk()
    obj = Student(root)
    root.mainloop()