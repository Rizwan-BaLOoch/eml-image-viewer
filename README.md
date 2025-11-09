# eml-image-viewer
A simple Python utility that reads .eml email files and automatically opens attached images (JPG or PNG) in your default viewer.

# 📧 EML Image Viewer

**EML Image Viewer** is a lightweight Python script that allows you to **open image attachments directly from `.eml` email files**.  
It’s useful when you’ve downloaded an email (for example, from Mailtrap or Outlook) and want to quickly view its attached images.

# 🚀 Features

- 📨 Opens and reads `.eml` (email) files  
- 🖼️ Automatically detects and opens attached images (`.png`, `.jpg`, `.jpeg`)  
- 💻 Works completely offline — no network connection required  
- 🧠 Simple, beginner-friendly Python example using the built-in `email` library and `Pillow`  

# 🧩 How It Works

1. The script asks you to **enter the full path** to your `.eml` file.  
2. It parses the email and looks for **image attachments**.  
3. Any attached images are **decoded and opened** using your system’s default image viewer.  

# 🧱 Requirements

Python 3.8 or newer  
Dependencies:
- `Pillow` (for opening and displaying images)

Install the dependency using:
pip install pillow

# 💡 Usage
Save the script as eml_image_viewer.py

Run it from your terminal:
python eml_image_viewer.py
Enter the path to your .eml file when prompted:
Enter the full path to the .eml file: C:\Users\YourName\Downloads\test_mail.em
The image attachments will automatically open in your default viewer.


## 🔒 Safety

This program:
Does not send data anywhere
Only runs locally on your system
Simply extracts and views attachments for educational or testing purposes

# 📄 License

This project is licensed under the MIT License.
You can freely use, modify, and share it for educational and non-commercial purposes.

# 👨‍💻 Author
Rizwan Majeed
📅 Created: November 2025
