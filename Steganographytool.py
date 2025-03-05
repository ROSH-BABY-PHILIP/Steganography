import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import cv2
import numpy as np
import wave
import os
from cryptography.fernet import Fernet

# Generate a key for encryption
KEY = Fernet.generate_key()
cipher = Fernet(KEY)

class SteganographyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Steganography Tool")
        self.root.geometry("400x300")
        
        tk.Label(root, text="Choose an operation:", font=("Arial", 14)).pack(pady=10)
        
        self.img_button = tk.Button(root, text="Image Steganography", command=self.image_steg, width=30)
        self.img_button.pack(pady=5)
        
        self.audio_button = tk.Button(root, text="Audio Steganography", command=self.audio_steg, width=30)
        self.audio_button.pack(pady=5)
        
        self.video_button = tk.Button(root, text="Video Steganography", command=self.video_steg, width=30)
        self.video_button.pack(pady=5)
    
    def image_steg(self):
        ImageSteganography()
    
    def audio_steg(self):
        AudioSteganography()
    
    def video_steg(self):
        VideoSteganography()

class ImageSteganography:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Image Steganography")
        self.window.geometry("400x200")
        
        tk.Label(self.window, text="Choose an action:", font=("Arial", 12)).pack(pady=10)
        
        self.encode_button = tk.Button(self.window, text="Encode Message", command=self.encode, width=30)
        self.encode_button.pack(pady=5)
        
        self.decode_button = tk.Button(self.window, text="Decode Message", command=self.decode, width=30)
        self.decode_button.pack(pady=5)
    
    def encode(self):
        file_path = filedialog.askopenfilename(filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")])
        if not file_path:
            return
        message = simpledialog.askstring("Input", "Enter the message to hide:")
        if not message:
            return
        
        encrypted_message = cipher.encrypt(message.encode()).decode()
        img = cv2.imread(file_path)
        binary_message = ''.join(format(ord(char), '08b') for char in encrypted_message)
        binary_message += '1111111111111110'  # Delimiter
        
        data_index = 0
        for row in img:
            for pixel in row:
                for i in range(3):
                    if data_index < len(binary_message):
                        pixel[i] = int(format(pixel[i], '08b')[:-1] + binary_message[data_index], 2)
                        data_index += 1
        
        output_path = filedialog.asksaveasfilename(defaultextension=".png")
        if output_path:
            cv2.imwrite(output_path, img)
            messagebox.showinfo("Success", "Message encoded successfully!")
    
    def decode(self):
        file_path = filedialog.askopenfilename(filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")])
        if not file_path:
            return
        
        img = cv2.imread(file_path)
        binary_message = ""
        for row in img:
            for pixel in row:
                for i in range(3):
                    binary_message += format(pixel[i], '08b')[-1]
        
        binary_message = binary_message.split('1111111111111110')[0]
        hidden_message = ''.join(chr(int(binary_message[i:i+8], 2)) for i in range(0, len(binary_message), 8))
        
        try:
            decrypted_message = cipher.decrypt(hidden_message.encode()).decode()
            messagebox.showinfo("Hidden Message", decrypted_message)
        except:
            messagebox.showerror("Error", "Failed to decode message.")

# Similarly, implement AudioSteganography and VideoSteganography

def main():
    root = tk.Tk()
    app = SteganographyApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

# Instructions to save and run the GUI application:
# 1. Save this script as 'steganography_tool.py'.
# 2. Open Command Prompt and navigate to the script directory.
# 3. Run the script using: python steganography_tool.py.
# 4. The GUI window will appear for interaction.
