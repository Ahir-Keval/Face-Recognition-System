import customtkinter as ctk
from tkinter import messagebox
import cv2
import os
import numpy as np
import theme

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x400")
        self.root.title("Train Models")
        theme.set_icon(self.root)
        
        # Center Frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.7)
        
        # Title label
        title_lbl = ctk.CTkLabel(main_frame, text="TRAIN DATASET ALGORITHM", font=ctk.CTkFont(size=24, weight="bold"))
        title_lbl.pack(fill="x", pady=30)
        
        # Train data button
        btn_train_data = ctk.CTkButton(main_frame, text="▶ START TRAINING", command=self.train_classifier, width=200, height=40, font=ctk.CTkFont(size=14, weight="bold"))
        btn_train_data.pack(pady=20)
        
        # Status label
        self.status_label = ctk.CTkLabel(main_frame, text="Ready to scan the dataset.", font=ctk.CTkFont(size=14), text_color="gray")
        self.status_label.pack(pady=20)

    def train_classifier(self):
        self.status_label.configure(text="Processing images... Training in progress...")
        self.root.update_idletasks()
        
        data_dir = "data"
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
            self.status_label.configure(text="No data directory found!")
            return
            
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith('.jpg') or file.endswith('.png')]
        
        if not path:
            self.status_label.configure(text="No images to train!")
            return

        faces = []
        ids = []
        
        for image in path:
            img = cv2.imread(image, cv2.IMREAD_GRAYSCALE)
            id = int(os.path.split(image)[1].split('.')[1])
            faces.append(img)
            ids.append(id)
        
        ids = np.array(ids)
        
        # Train classifier
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        
        self.status_label.configure(text="✅ Training Completed Successfully!", text_color="#00D4AA")
        messagebox.showinfo("Success", "Model trained successfully and saved to classifier.xml")

if __name__ == "__main__":
    root = ctk.CTk()
    obj = Train(root)
    root.mainloop()