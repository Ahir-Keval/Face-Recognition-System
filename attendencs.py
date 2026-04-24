import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import os
import csv
import theme

mydata = []

class atd:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x750+0+0")
        self.root.title("Attendance Management")
        theme.set_icon(self.root)
        theme.configure_ttk_styles(self.root)

        self.var_id = ctk.StringVar()
        self.var_roll = ctk.StringVar()
        self.var_name = ctk.StringVar()
        self.var_dep = ctk.StringVar()
        self.var_Time = ctk.StringVar()
        self.var_date = ctk.StringVar()
        self.var_att = ctk.StringVar(value="Present")
        self.var_image_path = ctk.StringVar()

        # Title
        title_lbl = ctk.CTkLabel(self.root, text="ATTENDANCE MATRIX", font=ctk.CTkFont(size=24, weight="bold"))
        title_lbl.pack(side="top", fill="x", pady=(20, 10))
        
        # Main Frame
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Left Frame
        left_frame = ctk.CTkFrame(main_frame)
        left_frame.place(relx=0, rely=0, relwidth=0.48, relheight=1)
        
        lbl_left_title = ctk.CTkLabel(left_frame, text="Attendance Log Details", font=ctk.CTkFont(size=18, weight="bold"))
        lbl_left_title.pack(anchor="w", pady=10, padx=10)
        
        form_container = ctk.CTkFrame(left_frame, fg_color="transparent")
        form_container.pack(fill="both", expand=True, padx=10, pady=20)
        
        fields = [
            ("ID:", self.var_id),
            ("Roll No:", self.var_roll),
            ("Name:", self.var_name),
            ("Department:", self.var_dep),
            ("Time:", self.var_Time),
            ("Date:", self.var_date),
            ("Image Path:", self.var_image_path)
        ]
        
        for i, (label_text, var) in enumerate(fields):
            lbl = ctk.CTkLabel(form_container, text=label_text)
            lbl.grid(row=i, column=0, padx=10, pady=10, sticky="w")
            
            entry = ctk.CTkEntry(form_container, textvariable=var, width=200)
            entry.grid(row=i, column=1, padx=10, pady=10, sticky="w")
            
        # Attendance Status Combo
        lbl = ctk.CTkLabel(form_container, text="Status:")
        lbl.grid(row=7, column=0, padx=10, pady=10, sticky="w")
        
        status_combo = ctk.CTkComboBox(form_container, variable=self.var_att, values=["Present", "Absent"], state="readonly", width=200)
        status_combo.grid(row=7, column=1, padx=10, pady=10, sticky="w")
        
        # Browse Img Button
        btn_browse = ctk.CTkButton(form_container, text="Browse", command=self.browse_image, fg_color="gray", hover_color="darkgray", width=100)
        btn_browse.grid(row=6, column=2, padx=10, pady=10)
        
        # Action Buttons
        btn_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        btn_import = ctk.CTkButton(btn_frame, text="Import CSV", command=self.csv_in)
        btn_import.pack(side="left", padx=5, expand=True, fill="x")
        
        btn_export = ctk.CTkButton(btn_frame, text="Export CSV", command=self.export_cvs)
        btn_export.pack(side="left", padx=5, expand=True, fill="x")
        
        btn_reset = ctk.CTkButton(btn_frame, text="Reset", command=self.reset, fg_color="gray", hover_color="darkgray")
        btn_reset.pack(side="left", padx=5, expand=True, fill="x")
        
        # Right Frame - Table
        right_frame = ctk.CTkFrame(main_frame)
        right_frame.place(relx=0.5, rely=0, relwidth=0.5, relheight=1)
        
        lbl_right_title = ctk.CTkLabel(right_frame, text="Live Attendance Feed", font=ctk.CTkFont(size=18, weight="bold"))
        lbl_right_title.pack(anchor="w", pady=10, padx=10)
        
        table_frame = ctk.CTkFrame(right_frame)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        self.Attendence_report = ttk.Treeview(
            table_frame,
            columns=("id", "roll", "name", "department", "time", "date", "attendance", "image"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )
        scroll_x.pack(side="bottom", fill="x")
        scroll_y.pack(side="right", fill="y")
        scroll_x.config(command=self.Attendence_report.xview)
        scroll_y.config(command=self.Attendence_report.yview)

        self.Attendence_report.heading("id", text="ID")
        self.Attendence_report.heading("roll", text="ROLL")
        self.Attendence_report.heading("name", text="NAME")
        self.Attendence_report.heading("department", text="DEPARTMENT")
        self.Attendence_report.heading("time", text="TIME")
        self.Attendence_report.heading("date", text="DATE")
        self.Attendence_report.heading("attendance", text="ATTENDANCE")
        self.Attendence_report.heading("image", text="IMAGE PATH")
        self.Attendence_report["show"] = "headings"
        
        for col in self.Attendence_report["columns"]:
            self.Attendence_report.column(col, width=100)

        self.Attendence_report.pack(fill="both", expand=1)
        self.Attendence_report.bind("<ButtonRelease>", self.get_Cur)

    def browse_image(self):
        filename = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Select Image File",
            filetypes=(("Image Files", "*.png;*.jpg;*.jpeg;*.bmp"), ("All Files", "*.*")),
        )
        if filename:
            self.var_image_path.set(filename)

    def fetch_data(self, rows):
        self.Attendence_report.delete(*self.Attendence_report.get_children())
        for i in rows:
            self.Attendence_report.insert("", "end", values=i)

    def csv_in(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*")),
        )
        if not fln: return
        with open(fln) as myfile:
            csv_r = csv.reader(myfile, delimiter=",")
            for i in csv_r:
                mydata.append(i)
            self.fetch_data(mydata)

    def export_cvs(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("Error", "No data found to export!")
                return False
            fln_expo = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV",
                filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*")),
            )
            if not fln_expo: return
            with open(fln_expo, mode="w", newline="") as myfile1:
                expo = csv.writer(myfile1, delimiter=",")
                for i in mydata:
                    expo.writerow(i)
                messagebox.showinfo("Export Successful", "Data exported successfully.")
        except Exception as sl:
            messagebox.showerror("Error", f"Due to: {str(sl)}")

    def get_Cur(self, event=""):
        cursor_row = self.Attendence_report.focus()
        content = self.Attendence_report.item(cursor_row)
        rows = content["values"]
        if rows:
            self.var_id.set(rows[0])
            self.var_roll.set(rows[1])
            self.var_name.set(rows[2])
            self.var_dep.set(rows[3])
            self.var_Time.set(rows[4])
            self.var_date.set(rows[5])
            self.var_att.set(rows[6])
            self.var_image_path.set(rows[7])

    def reset(self):
        self.var_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_Time.set("")
        self.var_date.set("")
        self.var_att.set("Present")
        self.var_image_path.set("")

if __name__ == "__main__":
    root = ctk.CTk()
    obj = atd(root)
    root.mainloop()
