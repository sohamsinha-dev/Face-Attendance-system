from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # First image
        img = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\face3.jpg")
        img = img.resize((500, 130))
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # Second image
        img1 = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\face1.jpg")
        img1 = img1.resize((500, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)

        # Third image
        img2 = Image.open(r"C:\Users\DELL\CSoham\Soham.py\Face recognization system imgaes\face2.jpg")
        img2 = img2.resize((530, 130))  # Adjusted to not exceed window width
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=530, height=130)

        # ======= Heading Label (White text on Red background) =======
        title_lbl = Label(self.root, 
                          text="FACE RECOGNISATION SYSTEM",
                          font=("times new roman", 35, "bold"),
                          bg="red", fg="white")
        title_lbl.place(x=0, y=130, width=1530, height=45)

        # Background image
        img3 = Image.open(r"C:\Users\DELL\Downloads\Csoham\Soham.py\Face recognization system imgaes\back.jpg")
        img3 = img3.resize((1530, 710))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=175, width=1530, height=610)  # shifted down to make space for title

        # Student Button
        student_btn = Button(bg_img, text="Student", font=("times new roman", 20, "bold"),
                             bg="blue", fg="white", width=15, height=2,
                             command=self.open_student_window)
        student_btn.place(x=100, y=100)

    def open_student_window(self):
        # Function to open student management window
        self.new_window = Toplevel(self.root)
        from Student import Student  # Ensure Student.py exists with class Student
        self.app = Student(self.new_window)


# Initialize the Tkinter window
root = Tk()
obj = Face_Recognition_System(root)
root.mainloop()

