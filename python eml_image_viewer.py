import os
import email
from email import policy
from io import BytesIO
from PIL import Image

# ---------- Ask user for the .eml file ----------
eml_path = input("Enter the full path to the .eml file: ").strip()

if not os.path.isfile(eml_path) or not eml_path.lower().endswith(".eml"):
    print("[!] Invalid file path or not an .eml file.")
    exit()

# ---------- Read the .eml file ----------
with open(eml_path, "rb") as f:
    msg = email.message_from_binary_file(f, policy=policy.default)

# ---------- Extract and open image attachments ----------
found_images = False
for part in msg.iter_attachments():
    filename = part.get_filename()
    if filename and any(filename.lower().endswith(ext) for ext in [".png", ".jpg", ".jpeg"]):
        found_images = True
        img_data = part.get_payload(decode=True)
        img = Image.open(BytesIO(img_data))
        print(f"[+] Opening image: {filename}")
        img.show()  # Opens the image in default viewer

if not found_images:
    print("[!] No image attachments found in this .eml file.")
