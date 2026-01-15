from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2

class Student:
    def __init__(self, root):  # Fixed constructor
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # === Variables ===
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semister = StringVar()
        self.var_stu_id = StringVar()
        self.var_stu_Name = StringVar()
        self.var_div = StringVar()
        self.var_Roll = StringVar()
        self.var_gen = StringVar()
        self.var_dob = StringVar()
        self.var_phone = StringVar()
        self.var_email = StringVar()
        self.var_address = StringVar()
        self.var_pin = StringVar()
        self.var_radio1 = StringVar()

        # === Top Images ===
        img_paths = [
            r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\Student 1.jpeg",
            r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\Student2.jpeg",
            r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\Student3.jpg"
        ]
        positions = [(0,0), (500,0), (1000,0)]
        widths = [500, 500, 530]  # third slightly smaller to fit

        for path, (x, y), w in zip(img_paths, positions, widths):
            img = Image.open(path).resize((w, 130))
            photo = ImageTk.PhotoImage(img)
            lbl = Label(self.root, image=photo)
            lbl.image = photo
            lbl.place(x=x, y=0, width=w, height=130)

        # === Background Image ===
        bg = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\background3.jpeg")
        bg = bg.resize((1530, 710))
        self.photoimg3 = ImageTk.PhotoImage(bg)
        bg_lbl = Label(self.root, image=self.photoimg3)
        bg_lbl.place(x=0, y=130, width=1530, height=710)

        title_lbl = Label(bg_lbl, text="STUDENT MANAGEMENT", font=("times new roman", 35, "bold"),
                          bg="red", fg="white")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # === Main Frames ===
        main_frame = Frame(bg_lbl, bd=2, relief=RIDGE)
        main_frame.place(x=0, y=50, width=1500, height=650)

        self.setup_left_frame(main_frame)
        self.setup_right_frame(main_frame)
        self.fetch_data()

    def setup_left_frame(self, parent):
        lf = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                        text="Student Details", font=("times new roman",12,"bold"))
        lf.place(x=10, y=10, width=730, height=580)

        # Add left header image
        imgl = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\Attendence.jpg")
        imgl = imgl.resize((720,130))
        photo_left = ImageTk.PhotoImage(imgl)
        lbl = Label(lf, image=photo_left)
        lbl.image = photo_left
        lbl.place(x=5, y=0, width=720, height=130)

        # Course Info
        ccf = LabelFrame(lf, bd=2, bg="white", relief=RIDGE,
                         text="Current Course Information", font=("times new roman",12,"bold"))
        ccf.place(x=5, y=135, width=720, height=150)

        labels = ["Stream", "Class", "Year", "Section"]
        combos = [
            ("Select Stream", ["Science","Commerce","Arts","Secondary Education"], self.var_dep),
            ("Select Class", ["1","2","3","4","5","6","7","8","9","10","11","12"], self.var_course),
            ("Select Year", ["2024-25","2023-24","2022-23","2021-22"], self.var_year),
            ("Select Section", ["A","B","C","D","E"], self.var_semister)
        ]
        for i, (text, vals, var) in enumerate(combos):
            Label(ccf, text=text, font=("times new roman",13,"bold"), bg="white").grid(row=i//2, column=(i%2)*2, padx=10, pady=5, sticky=W)
            cb = ttk.Combobox(ccf, textvariable=var, font=("times new roman",13,"bold"),
                              values=vals, state="readonly", width=17)
            cb.current(0)
            cb.grid(row=i//2, column=(i%2)*2+1, padx=2, pady=5, sticky=W)

        self.setup_student_info(lf)

    def setup_student_info(self, parent):
        csf = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                         text="Class Student Information", font=("times new roman",12,"bold"))
        csf.place(x=5, y=250, width=720, height=300)

        fields = [
            ("StudentID", self.var_stu_id),
            ("Student Name", self.var_stu_Name),
            ("Roll Number", self.var_Roll),
            ("School Name", self.var_div),
            ("Gender", self.var_gen),
            ("Date of birth", self.var_dob),
            ("Phone Number", self.var_phone),
            ("Email ID", self.var_email),
            ("Address", self.var_address),
            ("Pin Code", self.var_pin),
        ]
        for idx, (label, var) in enumerate(fields):
            r, c = divmod(idx, 2)
            Label(csf, text=label, font=("times new roman",13,"bold"), bg="white").grid(row=r, column=c*2, padx=10, pady=5, sticky=W)
            Entry(csf, textvariable=var, width=20, font=("times new roman",13,"bold")).grid(row=r, column=c*2+1, padx=10, pady=5, sticky=W)

        # Radios
        ttk.Radiobutton(csf, text="Take photo sample", variable=self.var_radio1, value="YES").grid(row=5, column=0, pady=5)
        ttk.Radiobutton(csf, text="No photo sample", variable=self.var_radio1, value="NO").grid(row=5, column=1, pady=5)

        # Buttons
        btnf = Frame(csf, bd=2, bg="white", relief=RIDGE)
        btnf.place(x=0, y=205, width=715, height=70)

        cmds = [
            ("Save", self.add_data),
            ("Update", self.update_data),
            ("Delete", self.delete_data),
            ("Reset", self.reset_data)
        ]
        for i, (text, cmd) in enumerate(cmds):
            Button(btnf, text=text, command=cmd, width=17,
                   font=("times new roman",13,"bold"), bg="blue", fg="white").grid(row=0, column=i)

        b2 = Frame(csf, bd=2, bg="white", relief=RIDGE)
        b2.place(x=0, y=275, width=715, height=35)
        Button(b2, text="Take Photo Sample", width=35,
               font=("times new roman",13,"bold"), bg="blue", fg="white").grid(row=0, column=0)
        Button(b2, text="Update Photo Sample", width=35,
               font=("times new roman",13,"bold"), bg="blue", fg="white").grid(row=0, column=1)

    def setup_right_frame(self, parent):
        rf = LabelFrame(parent, bd=2, bg="white", relief=RIDGE,
                        text="Student Details", font=("times new roman",12,"bold"))
        rf.place(x=780, y=10, width=660, height=580)

        img = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\student6.jpeg")
        img = img.resize((720,130))
        photo = ImageTk.PhotoImage(img)
        lbl = Label(rf, image=photo)
        lbl.image = photo
        lbl.place(x=5, y=0, width=720, height=130)

        sf = LabelFrame(rf, bd=2, bg="white", relief=RIDGE,
                        text="Search System", font=("times new roman",12,"bold"))
        sf.place(x=5, y=135, width=710, height=70)

        Label(sf, text="Search By:", font=("times new roman",13,"bold"), bg="red", fg="white").grid(row=0, column=0, padx=10)
        ttk.Combobox(sf, font=("times new roman",13,"bold"), width=15, state="readonly")\
                .grid(row=0, column=1, padx=2)
        Entry(sf, width=15, font=("times new roman",12,"bold")).grid(row=0, column=2, padx=10)
        Button(sf, text="Search", width=11, font=("times new roman",12,"bold"), bg="blue", fg="white").grid(row=0, column=3, padx=4)
        Button(sf, text="Show All", width=11, font=("times new roman",12,"bold"), bg="blue", fg="white").grid(row=0, column=4, padx=4)

        tf = Frame(rf, bd=2, bg="white", relief=RIDGE)
        tf.place(x=5, y=210, width=650, height=350)

        sx = ttk.Scrollbar(tf, orient=HORIZONTAL)
        sy = ttk.Scrollbar(tf, orient=VERTICAL)
        columns = ("Stream","Class","year","Sec","id","name","School_name","roll","gender","Dob","email","phone","address","photo")
        self.student_table = ttk.Treeview(tf, columns=columns,
                                           xscrollcommand=sx.set, yscrollcommand=sy.set, show="headings")
        sx.pack(side=BOTTOM, fill=X); sy.pack(side=RIGHT, fill=Y)
        sx.config(command=self.student_table.xview)
        sy.config(command=self.student_table.yview)

        for col in columns:
            self.student_table.heading(col, text=col.title())
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)

    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_stu_Name.get()=="" or self.var_stu_id.get()=="":
            messagebox.showerror("Error", "All required fields", parent=self.root)
            return
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Root", database="face_recognizer")
            cursor = conn.cursor()
            sql = """INSERT INTO student
                     (dep, course, year, semester, student_id, student_name, div, Roll, gen, dob, phone, email, address, pin, photo)
                     VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
            data = (
                self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semister.get(),
                self.var_stu_id.get(), self.var_stu_Name.get(), self.var_div.get(), self.var_Roll.get(),
                self.var_gen.get(), self.var_dob.get(), self.var_phone.get(), self.var_email.get(),
                self.var_address.get(), self.var_pin.get(), self.var_radio1.get()
            )
            cursor.execute(sql, data)
            conn.commit()
            conn.close()
            self.fetch_data()
            messagebox.showinfo("Success", "Student added successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Database Error", f"Due to: {e}", parent=self.root)

    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="Root", database="face_recognizer")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM student")
        rows = cursor.fetchall()
        if rows:
            self.student_table.delete(*self.student_table.get_children())
            for r in rows:
                self.student_table.insert("", END, values=r)
        conn.close()

    def get_cursor(self, event=""):
        sel = self.student_table.focus()
        values = self.student_table.item(sel, 'values')
        if not values: return
        (
            self.var_dep, self.var_course, self.var_year, self.var_semister,
            self.var_stu_id, self.var_stu_Name, self.var_div, self.var_Roll,
            self.var_gen, self.var_dob, self.var_email, self.var_phone,
            self.var_address, self.var_radio1
        ) = map(StringVar, [{}]*14)  # Ensuring correct binds
        for var, val in zip([
            self.var_dep, self.var_course, self.var_year, self.var_semister,
            self.var_stu_id, self.var_stu_Name, self.var_div, self.var_Roll,
            self.var_gen, self.var_dob, self.var_email, self.var_phone,
            self.var_address, self.var_radio1
        ], values):
            var.set(val)

    def update_data(self):
        if self.var_stu_id.get()=="":
            messagebox.showerror("Error", "Select a record first", parent=self.root)
            return
        if messagebox.askyesno("Update", "Confirm update?", parent=self.root):
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Root", database="face_recognizer")
                cursor = conn.cursor()
                sql = """UPDATE student SET
                             Dep=%s, course=%s, year=%s, semester=%s, student_name=%s, div=%s,
                             Roll=%s, gen=%s, dob=%s, phone=%s, email=%s, address=%s, pin=%s, photo=%s
                         WHERE student_id=%s"""
                data = (
                    self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_semister.get(),
                    self.var_stu_Name.get(), self.var_div.get(), self.var_Roll.get(), self.var_gen.get(),
                    self.var_dob.get(), self.var_phone.get(), self.var_email.get(), self.var_address.get(),
                    self.var_pin.get(), self.var_radio1.get(), self.var_stu_id.get()
                )
                cursor.execute(sql, data)
                conn.commit()
                conn.close()
                self.fetch_data()
                messagebox.showinfo("Success", "Record updated", parent=self.root)
            except Exception as e:
                messagebox.showerror("Database Error", f"Due to: {e}", parent=self.root)

    def delete_data(self):
        if self.var_stu_id.get()=="":
            messagebox.showerror("Error", "Select a record", parent=self.root)
            return
        if messagebox.askyesno("Delete", "Confirm deletion?", parent=self.root):
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Root", database="face_recognizer")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM student WHERE student_id=%s", (self.var_stu_id.get(),))
                conn.commit()
                conn.close()
                self.fetch_data()
                messagebox.showinfo("Deleted", "Record removed", parent=self.root)
            except Exception as e:
                messagebox.showerror("Database Error", f"Due to: {e}", parent=self.root)

    def reset_data(self):
        for var in [
            self.var_dep, self.var_course, self.var_year, self.var_semister,
            self.var_stu_id, self.var_stu_Name, self.var_div, self.var_Roll,
            self.var_gen, self.var_dob, self.var_phone,
            self.var_email, self.var_address, self.var_pin, self.var_radio1
        ]:
            var.set("")

if __name__ == "__main__":
    root = Tk()
    app = Student(root)
    root.mainloop()
