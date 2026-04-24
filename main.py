import customtkinter as ctk
from tkinter import messagebox
import os
import time
import theme

from student import Student
from f_r import f_d
from attendencs import atd
from train import Train
from devloper import Devloper

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x750+0+0")
        self.root.title("Face Recognition System")
        theme.set_icon(self.root)
        
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Header Frame
        header_frame = ctk.CTkFrame(self.root, corner_radius=0, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 0))

        title_lbl = ctk.CTkLabel(header_frame, text="⚡ FACIAL RECOGNITION ATTENDANCE SYSTEM ⚡", 
                                font=ctk.CTkFont(family="Helvetica", size=32, weight="bold"),
                                text_color="#3B8ED0") # Default CTk Blue Accent
        title_lbl.pack(pady=5)

        subtitle_lbl = ctk.CTkLabel(header_frame, text="Smart AI-powered attendance tracking platform", 
                                   font=ctk.CTkFont(family="Helvetica", size=14), text_color="gray70")
        subtitle_lbl.pack()

        # Grid Cards (Main Content)
        main_content = ctk.CTkFrame(self.root, fg_color="transparent")
        main_content.grid(row=1, column=0, pady=40)
        
        card_width = 250
        card_height = 150

        # Row 1
        self.create_card(main_content, "Student Details", "🎓", self.student_details, 0, 0, width=card_width, height=card_height)
        self.create_card(main_content, "Face Detector", "📸", self.face_d, 0, 1, width=card_width, height=card_height, primary=True)
        self.create_card(main_content, "Attendance Matrix", "📋", self.attendence, 0, 2, width=card_width, height=card_height)

        # Row 2
        self.create_card(main_content, "Train Models", "🧠", self.train, 1, 0, width=card_width, height=card_height)
        self.create_card(main_content, "Dataset Photos", "📂", self.open_img, 1, 1, width=card_width, height=card_height)
        self.create_card(main_content, "Developer Info", "👤", self.devp, 1, 2, width=card_width, height=card_height)

        # Exit
        exit_btn = ctk.CTkButton(main_content, text="SHUTDOWN SYSTEM", command=self.exit_window, width=300, height=50,
                                fg_color="#E74C3C", hover_color="#C0392B", font=ctk.CTkFont(size=14, weight="bold"))
        exit_btn.grid(row=2, column=0, columnspan=3, pady=(40, 0))

        # Footer Status Bar
        footer_frame = ctk.CTkFrame(self.root, height=40, corner_radius=0)
        footer_frame.grid(row=2, column=0, sticky="sew")
        
        self.time_lbl = ctk.CTkLabel(footer_frame, text="", font=ctk.CTkFont(size=12))
        self.time_lbl.pack(side="right", padx=20, pady=5)
        
        status_lbl = ctk.CTkLabel(footer_frame, text="System: Active | v4.0.0 CustomTkinter Edition", font=ctk.CTkFont(size=12), text_color="gray60")
        status_lbl.pack(side="left", padx=20, pady=5)
        
        self.update_clock()

    def create_card(self, parent, text, icon, command, row, col, width, height, primary=False):
        # We simulate a rich card with a button
        btn = ctk.CTkButton(parent, text=f"{icon}\n\n{text}", command=command, 
                           width=width, height=height, 
                           font=ctk.CTkFont(size=20, weight="bold"),
                           corner_radius=15)
        if primary:
            # Let it use the default blue theme button color
            pass
        else:
            # Use secondary gray/dark color
            btn.configure(fg_color="#2B2B2B", hover_color="#1F538D", text_color="#FFFFFF")
            
        btn.grid(row=row, column=col, padx=20, pady=20)

    def update_clock(self):
        current_time = time.strftime('%H:%M:%S | %A, %B %d, %Y')
        self.time_lbl.configure(text=current_time)
        self.root.after(1000, self.update_clock)
        
    def open_img(self):
        try:
            if not os.path.exists("data"):
                os.makedirs("data")
            os.startfile("data")
        except Exception as e:
            messagebox.showerror("Error", f"Cannot open folder: {str(e)}")
            
    def exit_window(self):
        res = messagebox.askyesno("Exit", "Are you sure you want to exit?")
        if res:
            self.root.destroy()
            
    def student_details(self):
        new_window = ctk.CTkToplevel(self.root)
        self.app = Student(new_window)
        new_window.after(200, new_window.lift)
        
    def face_d(self):
        new_window = ctk.CTkToplevel(self.root)
        self.app = f_d(new_window)
        new_window.after(200, new_window.lift)
        
    def attendence(self):
        new_window = ctk.CTkToplevel(self.root)
        self.app = atd(new_window)
        new_window.after(200, new_window.lift)
        
    def train(self):
        new_window = ctk.CTkToplevel(self.root)
        self.app = Train(new_window)
        new_window.after(200, new_window.lift)
        
    def devp(self):
        new_window = ctk.CTkToplevel(self.root)
        self.app = Devloper(new_window)
        new_window.after(200, new_window.lift)

if __name__ == "__main__":
    root = ctk.CTk()
    app = Face_Recognition_System(root)
    root.mainloop()
