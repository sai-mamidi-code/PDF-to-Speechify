import tkinter as tk
from tkinter import filedialog
from PyPDF2 import PdfReader
import os
from gtts import gTTS

# Dummy database for storing user data
users = {"user1": "password1", "user2": "password2"}

# Function to convert PDF to text
def convert_pdf_to_text(pdf_path):
    text = ""
    reader = PdfReader(pdf_path)
    for page in reader.pages:
        text += page.extract_text() or ""  # Ensure no NoneType error
    return text

# Function to convert text to audio
def text_to_audio(text, audio_file):
    tts = gTTS(text=text, lang='en')
    tts.save(audio_file)

# Function to open file dialog for selecting PDF
def select_pdf_file():
    file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    if file_path:
        text = convert_pdf_to_text(file_path)
        if not text.strip():  # Check if text is empty after removing spaces
            print("Error: No text found in PDF!")
            return
        audio_file = os.path.splitext(file_path)[0] + ".mp3"
        text_to_audio(text, audio_file)
        os.system(f'start "" "{audio_file}"')  # Windows: play audio

# Function to handle user login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username in users and users[username] == password:
        login_status.config(text="Login Successful!", fg="green")
        convert_btn.config(state="normal")
    else:
        login_status.config(text="Invalid username or password", fg="red")

# Function to handle user registration
def register():
    username = new_username_entry.get()
    password = new_password_entry.get()

    if username not in users:
        users[username] = password
        register_status.config(text="Registration Successful!", fg="green")
    else:
        register_status.config(text="Username already exists", fg="red")

# GUI
root = tk.Tk()
root.title("PDF to Audio Converter")

# Login Frame
login_frame = tk.Frame(root)
login_frame.pack(pady=20)

username_label = tk.Label(login_frame, text="Username:")
username_label.grid(row=0, column=0, padx=5, pady=5)
username_entry = tk.Entry(login_frame)
username_entry.grid(row=0, column=1, padx=5, pady=5)

password_label = tk.Label(login_frame, text="Password:")
password_label.grid(row=1, column=0, padx=5, pady=5)
password_entry = tk.Entry(login_frame, show="*")
password_entry.grid(row=1, column=1, padx=5, pady=5)

login_button = tk.Button(login_frame, text="Login", command=login)
login_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

login_status = tk.Label(login_frame, text="", fg="black")
login_status.grid(row=3, column=0, columnspan=2)

# Registration Frame
register_frame = tk.Frame(root)
register_frame.pack(pady=20)

new_username_label = tk.Label(register_frame, text="New Username:")
new_username_label.grid(row=0, column=0, padx=5, pady=5)
new_username_entry = tk.Entry(register_frame)
new_username_entry.grid(row=0, column=1, padx=5, pady=5)

new_password_label = tk.Label(register_frame, text="New Password:")
new_password_label.grid(row=1, column=0, padx=5, pady=5)
new_password_entry = tk.Entry(register_frame, show="*")
new_password_entry.grid(row=1, column=1, padx=5, pady=5)

register_button = tk.Button(register_frame, text="Register", command=register)
register_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

register_status = tk.Label(register_frame, text="", fg="black")
register_status.grid(row=3, column=0, columnspan=2)

# Convert PDF to Audio Button
convert_btn = tk.Button(root, text="Convert PDF to Audio", command=select_pdf_file, state="disabled")
convert_btn.pack(pady=20)

root.mainloop()
