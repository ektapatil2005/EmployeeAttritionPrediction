import tkinter as tk
from tkinter import messagebox
import pickle
import numpy as np
from PIL import Image, ImageTk
import os

# =============================
# Load Model
# =============================
try:
    model = pickle.load(open("attrition_model.pkl", "rb"))
    print("✅ Model Loaded Successfully")
except Exception as e:
    print("❌ Model not found:", e)

# =============================
# Window Setup
# =============================
root = tk.Tk()
root.title("Employee Attrition Predictor")
root.state("zoomed")  # Fullscreen (Windows)
# root.attributes("-fullscreen", True)  # Use for Mac/Linux

# =============================
# Background Image Setup
# =============================
current_path = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(current_path, "background.jpg")

bg_original = Image.open(image_path)

bg_label = tk.Label(root)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def resize_background(event):
    new_width = event.width
    new_height = event.height

    resized = bg_original.resize((new_width, new_height), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(resized)

    bg_label.config(image=bg_photo)
    bg_label.image = bg_photo  # Keep reference

root.bind("<Configure>", resize_background)

# =============================
# Header
# =============================
header = tk.Frame(root, bg="#3F51B5", height=120)
header.place(relwidth=1)

tk.Label(header,
         text="Employee Attrition Prediction System",
         bg="#3F51B5",
         fg="white",
         font=("Poppins", 24, "bold")).pack(pady=(30, 5))

tk.Label(header,
         text="Predict whether an employee may stay or leave",
         bg="#3F51B5",
         fg="#C5CAE9",
         font=("Poppins", 14)).pack()

# =============================
# Form Card
# =============================
form_frame = tk.Frame(root, bg="#F5F5F5", bd=3, relief="ridge")
form_frame.place(relx=0.5, rely=0.50, anchor="center")

FONT_LABEL = ("Poppins", 13)
FONT_ENTRY = ("Poppins", 12)

def create_input(label_text, row, emoji):
    tk.Label(form_frame,
             text=f"{emoji}  {label_text}",
             bg="#F5F5F5",
             font=FONT_LABEL).grid(row=row, column=0,
                                   sticky="w", padx=40, pady=12)

    entry = tk.Entry(form_frame, width=30, font=FONT_ENTRY)
    entry.grid(row=row, column=1, padx=40, pady=12)
    return entry

age_entry = create_input("Employee Age (18–60):", 0, "👤")
income_entry = create_input("Monthly Income (1000–20000):", 1, "💰")
job_entry = create_input("Job Level (1–5):", 2, "📊")
years_entry = create_input("Total Working Years (0–40):", 3, "⏳")
company_entry = create_input("Years at Company (0–40):", 4, "🏢")
satisfaction_entry = create_input("Job Satisfaction (1–4):", 5, "⭐")
overtime_entry = create_input("OverTime (Yes=1, No=0):", 6, "⏰")

# =============================
# Prediction Function
# =============================
def predict():
    try:
        features = np.array([[float(age_entry.get()),
                              float(income_entry.get()),
                              float(job_entry.get()),
                              float(years_entry.get()),
                              float(company_entry.get()),
                              float(satisfaction_entry.get()),
                              float(overtime_entry.get())]])

        result = model.predict(features)

        if result[0] == 1:
            messagebox.showwarning("Prediction Result",
                                   "⚠ Employee may LEAVE the company.")
        else:
            messagebox.showinfo("Prediction Result",
                                "✅ Employee is likely to STAY.")
    except:
        messagebox.showerror("Error",
                             "Please enter valid numeric values!")

# =============================
# BIG Professional Predict Button
# =============================
predict_btn = tk.Button(root,
                        text="🔮  Predict Attrition",
                        font=("Poppins", 18, "bold"),
                        bg="#1976D2",
                        fg="white",
                        activebackground="#1565C0",
                        activeforeground="white",
                        padx=60,
                        pady=15,
                        bd=0,
                        command=predict)

predict_btn.place(relx=0.5, rely=0.78, anchor="center")

# =============================
# Model Info Box
# =============================
info_frame = tk.Frame(root, bg="#E8EAF6")
info_frame.place(relx=0.5, rely=0.87, anchor="center")

tk.Label(info_frame,
         text="• Model: RandomForestClassifier  |  Accuracy ≈ 87%",
         bg="#E8EAF6",
         fg="#1A237E",
         font=("Poppins", 12)).pack(padx=25, pady=10)

# =============================
# Footer
# =============================
tk.Label(root,
         text="Created by Ekta Patil 💻",
         bg="white",
         fg="#555555",
         font=("Poppins", 11, "italic")).place(relx=0.5,
                                               rely=0.95,
                                               anchor="center")

root.mainloop()