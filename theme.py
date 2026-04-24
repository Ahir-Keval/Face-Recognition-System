import customtkinter as ctk
from tkinter import ttk
import os

# Set global CustomTkinter themes
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

def configure_ttk_styles(root):
    """
    Since CustomTkinter doesn't have a native Treeview yet,
    we configure standard ttk.Treeview to seamlessly match the CTk dark theme.
    """
    style = ttk.Style(root)
    if 'clam' in style.theme_names():
        style.theme_use("clam")
        
    bg_color = ctk.ThemeManager.theme["CTkFrame"]["top_fg_color"][1]
    text_color = ctk.ThemeManager.theme["CTkLabel"]["text_color"][1]
    selected_color = ctk.ThemeManager.theme["CTkButton"]["fg_color"][1]
    
    style.configure("Treeview", 
                    background=bg_color,
                    foreground=text_color,
                    fieldbackground=bg_color,
                    borderwidth=0,
                    rowheight=35)
    style.map('Treeview', background=[('selected', selected_color)])

    style.configure("Treeview.Heading",
                    background=ctk.ThemeManager.theme["CTkWindow"]["fg_color"][1],
                    foreground=text_color,
                    relief="flat",
                    font=("Helvetica", 12, "bold"))
    style.map("Treeview.Heading",
              background=[('active', bg_color)])

def set_icon(root):
    """
    Safely set the window icon to avoid Linux TclError crashes.
    """
    try:
        if os.name == 'nt' and os.path.exists("face.ico"):
            root.wm_iconbitmap("face.ico")
    except Exception:
        pass
