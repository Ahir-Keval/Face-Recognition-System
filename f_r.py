import customtkinter as ctk
import mysql.connector
import cv2
from datetime import datetime
import os
import theme

class f_d:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x400")
        self.root.title("Face Recognition")
        theme.set_icon(self.root)
        
        # Center Frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.7)

        title_lbl = ctk.CTkLabel(main_frame, text="LIVE FACE DETECTION", font=ctk.CTkFont(size=24, weight="bold"))
        title_lbl.pack(pady=30)
        
        desc_lbl = ctk.CTkLabel(main_frame, text="Ensure your webcam is connected and the space is well-lit.", font=ctk.CTkFont(size=14))
        desc_lbl.pack()

        btn_face_recognition = ctk.CTkButton(main_frame, text="📷 START RECOGNITION", command=self.face_recog, width=200, height=40, font=ctk.CTkFont(size=14, weight="bold"))
        btn_face_recognition.pack(pady=40)
        
        footer = ctk.CTkLabel(main_frame, text="Press 'ESC' in the video window to close it.", font=ctk.CTkFont(size=12), text_color="gray")
        footer.pack()

    def mark_attend(self, roll, name, dep, face_image):
        photo_dir = "attendance_photos"
        if not os.path.exists(photo_dir):
            os.makedirs(photo_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        photo_filename = f"{photo_dir}/{roll}_{timestamp}.jpg"
        cv2.imwrite(photo_filename, face_image)
        
        attendance_dir = "attendance"
        if not os.path.exists(attendance_dir):
            os.makedirs(attendance_dir)

        current_date=datetime.now().strftime("%Y-%m-%d")
        attendance_file=f"{attendance_dir}/attendance_{current_date}.csv"
        if not os.path.exists(attendance_file):
            with open(attendance_file, "w", newline="\n") as f:
                f.write("Attendance_id,Roll,Name,Department,Time,Date,Status,Photo\n")
        
        with open(attendance_file, "r+", newline="\n") as f:
            my_data = f.readlines()
            roll_list = [line.split(",")[1].strip() for line in my_data if len(line.split(",")) > 1]
            
            if roll not in roll_list:
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtstring = now.strftime("%H:%M:%S")
                
                attendance_id = len(my_data) + 1 if my_data else 1
                
                if not my_data or my_data[-1].endswith("\n"):
                    f.write(f"{attendance_id},{roll},{name},{dep},{dtstring},{d1},Present,{photo_filename}\n")
                else:
                    f.write(f"\n{attendance_id},{roll},{name},{dep},{dtstring},{d1},Present,{photo_filename}\n")

    def query_database(self, student_id):
        conn = None
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="test@123", database="face_recognizer")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Name, roll, dep FROM student1 WHERE Student_id=%s", (student_id,))
            result = my_cursor.fetchone()
            return {"name": result[0], "roll": result[1], "dep": result[2]} if result else None
        except mysql.connector.Error as err:
            print(f"Database error: {err}")
            return None
        finally:
            if conn:
                conn.close()

    def draw_boundary(self, img, classifier, scaleFactor, minNeighbors, color, clf):
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
        
        for (x, y, w, h) in features:
            cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
            try:
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                if confidence >= 80: 
                    details = self.query_database(id)
                    if details:
                        roll, name, dep = details["roll"], details["name"], details["dep"]
                        cv2.putText(img, f"Roll: {roll}", (x, y - 50), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)                 
                        cv2.putText(img, f"Name: {name}", (x, y - 25), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)                    
                        cv2.putText(img, f"Dep: {dep}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
                        
                        face_image = img[y:y + h, x:x + w]
                        self.mark_attend(roll, name, dep, face_image)
                else: 
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "UNKNOWN FACE", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
            except Exception as e:
                pass

        return img

    def face_recog(self):
        if not os.path.exists("classifier.xml"):
            from tkinter import messagebox
            messagebox.showerror("Error", "Model is not trained. Train data first.")
            return
            
        facecascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        videocap = cv2.VideoCapture(0)
        if not videocap.isOpened():
            from tkinter import messagebox
            messagebox.showerror("Error", "Could not open webcam.")
            return

        while True:
            ret, img = videocap.read()
            if not ret:
                break

            img = self.draw_boundary(img, facecascade, 1.1, 10, (0, 255, 0), clf)
            cv2.imshow("WELCOME TO FACE RECOGNITION", img)

            if cv2.waitKey(1) == 27:  
                break

        videocap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = ctk.CTk()
    obj = f_d(root)
    root.mainloop()
