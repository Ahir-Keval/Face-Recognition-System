import customtkinter as ctk
import os
import theme

class Devloper:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x400")
        self.root.title("Developer Information")
        theme.set_icon(self.root)
        
        # Center Frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.7)
        
        # Title label
        title_lbl = ctk.CTkLabel(main_frame, text="DEVELOPER TEAM", font=ctk.CTkFont(size=24, weight="bold"))
        title_lbl.pack(fill="x", pady=20)
        
        desc = ctk.CTkLabel(main_frame, text="This robust facial recognition system replaces manual logbooks\nwith smart, automated AI attendance tracking.", justify="center", font=ctk.CTkFont(size=14))
        desc.pack(pady=10)
        
        version_lbl = ctk.CTkLabel(main_frame, text="Version: 3.0.0 (CustomTkinter App)\nStatus: Active | Tech: Python, OpenCV, CustomTkinter, MySQL", font=ctk.CTkFont(size=12), text_color="gray")
        version_lbl.pack(pady=20)
        
        # Button
        btn_photos = ctk.CTkButton(main_frame, text="📸 View Photo Dataset directory", command=self.open_img, width=250, height=40)
        btn_photos.pack(pady=10)

    def open_img(self):
        try:
            if not os.path.exists("data"):
                os.makedirs("data")
            os.startfile("data")
        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Error", f"Cannot open folder: {str(e)}")

if __name__ == "__main__":
    root = ctk.CTk()
    obj = Devloper(root)
    root.mainloop()
