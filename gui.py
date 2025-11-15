import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
from encoding import embed_message_in_image
from decoding import decode_message_from_image
import os
from PIL import Image, ImageTk
import time

class SteganographyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography Tool")
        self.root.geometry("720x650")
        self.root.configure(bg="#f5f5f5")
        self.root.resizable(False, False)
        
        # Password setup
        self.PASSWORD = "123456"
        
        # Modern professional color scheme
        self.bg_color = "#f5f5f5"
        self.card_color = "#ffffff"
        self.text_color = "#333333"
        self.accent_color = "#4285f4"
        self.button_color = "#4285f4"
        self.hover_color = "#3367d6"
        self.success_color = "#0f9d58"
        self.error_color = "#db4437"
        
        # Create main container with shadow effect
        self.main_frame = tk.Frame(root, bg="#e0e0e0", padx=1, pady=1)
        self.main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        self.card_frame = tk.Frame(self.main_frame, bg=self.card_color, padx=20, pady=20)
        self.card_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create UI elements
        self.create_header()
        self.create_image_section()
        self.create_message_section()
        self.create_progress_bar()
        self.create_action_buttons()
        
        # Preview window setup
        self.preview_window = None
        self.preview_label = None
        
    def create_header(self):
        header_frame = tk.Frame(self.card_frame, bg=self.card_color)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Application title
        tk.Label(header_frame, text="IMAGE STEGANOGRAPHY", 
                font=("Roboto", 20, "bold"), 
                bg=self.card_color, fg=self.accent_color).pack()
        
        # Subtitle
        tk.Label(header_frame, text="Hide and Reveal Secret Messages in Images", 
                font=("Roboto", 10), 
                bg=self.card_color, fg="#666666").pack(pady=(5, 0))
        
        # Separator
        ttk.Separator(header_frame, orient='horizontal').pack(fill=tk.X, pady=10)
        
    def create_image_section(self):
        frame = tk.Frame(self.card_frame, bg=self.card_color)
        frame.pack(fill=tk.X, pady=10)
        
        tk.Label(frame, text="SELECT IMAGE", font=("Roboto", 11, "bold"), 
                bg=self.card_color, fg=self.text_color).pack(anchor="w")
        
        # File selection entry with browse button
        entry_frame = tk.Frame(frame, bg=self.card_color)
        entry_frame.pack(fill=tk.X, pady=5)
        
        self.image_entry = ttk.Entry(entry_frame, font=("Roboto", 10), width=40)
        self.image_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.browse_button = tk.Button(entry_frame, text="Browse", font=("Roboto", 10), 
                                     bg=self.button_color, fg="white", relief=tk.FLAT,
                                     activebackground=self.hover_color, padx=15)
        self.browse_button.pack(side=tk.LEFT)
        
        # Button hover effects
        self.browse_button.bind("<Enter>", lambda e: self.browse_button.config(bg=self.hover_color))
        self.browse_button.bind("<Leave>", lambda e: self.browse_button.config(bg=self.button_color))
        self.browse_button.config(command=self.browse_file)
        
    def create_message_section(self):
        frame = tk.Frame(self.card_frame, bg=self.card_color)
        frame.pack(fill=tk.X, pady=10)
        
        tk.Label(frame, text="SECRET MESSAGE", font=("Roboto", 11, "bold"), 
                bg=self.card_color, fg=self.text_color).pack(anchor="w")
        
        # Text area with scrollbar
        text_frame = tk.Frame(frame, bg=self.card_color)
        text_frame.pack(fill=tk.X, pady=5)
        
        self.message_text = tk.Text(text_frame, height=8, wrap=tk.WORD, 
                                  font=("Roboto", 10), bg="#fafafa", fg=self.text_color,
                                  relief=tk.SOLID, borderwidth=1, padx=10, pady=10)
        scrollbar = ttk.Scrollbar(text_frame)
        
        self.message_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.message_text.yview)
        
        self.message_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def create_progress_bar(self):
        self.progress_frame = tk.Frame(self.card_frame, bg=self.card_color)
        self.progress_frame.pack(fill=tk.X, pady=15)
        
        self.progress = ttk.Progressbar(self.progress_frame, mode="determinate", 
                                      length=100, style="blue.Horizontal.TProgressbar")
        self.progress.pack(fill=tk.X)
        
    def create_action_buttons(self):
        button_frame = tk.Frame(self.card_frame, bg=self.card_color)
        button_frame.pack(pady=10)
        
        # Embed Button
        self.embed_button = tk.Button(button_frame, text="EMBED MESSAGE", 
                                    font=("Roboto", 11, "bold"), 
                                    bg=self.success_color, fg="white", 
                                    relief=tk.FLAT, padx=25, pady=8,
                                    activebackground="#0b8043")
        self.embed_button.pack(side=tk.LEFT, padx=10)
        
        # Decode Button
        self.decode_button = tk.Button(button_frame, text="DECODE MESSAGE", 
                                     font=("Roboto", 11, "bold"), 
                                     bg=self.button_color, fg="white", 
                                     relief=tk.FLAT, padx=25, pady=8,
                                     activebackground=self.hover_color)
        self.decode_button.pack(side=tk.LEFT, padx=10)
        
        # Button hover effects
        self.embed_button.bind("<Enter>", lambda e: self.embed_button.config(bg="#0b8043"))
        self.embed_button.bind("<Leave>", lambda e: self.embed_button.config(bg=self.success_color))
        self.embed_button.config(command=self.embed_message)
        
        self.decode_button.bind("<Enter>", lambda e: self.decode_button.config(bg=self.hover_color))
        self.decode_button.bind("<Leave>", lambda e: self.decode_button.config(bg=self.button_color))
        self.decode_button.config(command=self.decode_message)
        
    def browse_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png;*.jpg;*.bmp")],
            title="Select an Image File"
        )
        if file_path:
            self.image_entry.delete(0, tk.END)
            self.image_entry.insert(0, file_path)
            self.show_image_preview(file_path)
            
    def show_image_preview(self, image_path):
        # Close previous preview if exists
        if self.preview_window:
            self.preview_window.destroy()
            
        # Create new preview window
        self.preview_window = tk.Toplevel(self.root)
        self.preview_window.title("Image Preview")
        self.preview_window.geometry("+100+100")
        self.preview_window.resizable(False, False)
        
        # Add window shadow effect
        self.preview_window.attributes('-alpha', 0.95)
        
        try:
            img = Image.open(image_path)
            img.thumbnail((450, 450))
            photo = ImageTk.PhotoImage(img)
            
            self.preview_label = tk.Label(self.preview_window, image=photo, bg="white")
            self.preview_label.image = photo
            self.preview_label.pack(padx=1, pady=1)
            
            # Add border
            border_frame = tk.Frame(self.preview_window, bg="#cccccc")
            border_frame.pack()
            border_frame.lower(self.preview_label)
            
            # Close after 10 seconds
            self.preview_window.after(10000, self.preview_window.destroy)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {e}")
            if self.preview_window:
                self.preview_window.destroy()
                
    def embed_message(self):
        # Password verification
        input_password = simpledialog.askstring(
            "Password Required", 
            "Enter password to embed message:", 
            parent=self.root, 
            show='*'
        )
        if input_password != self.PASSWORD:
            messagebox.showerror("Error", "Incorrect password!", parent=self.root)
            return
            
        image_path = self.image_entry.get()
        secret_message = self.message_text.get("1.0", tk.END).strip()

        if not os.path.exists(image_path):
            messagebox.showerror("Error", "Please select a valid image file!", parent=self.root)
            return

        if not secret_message:
            messagebox.showerror("Error", "Please enter a secret message!", parent=self.root)
            return

        try:
            # Show processing animation
            self.animate_progress(0.01)  # Very fast progress
            
            # Embed the message
            output_path = embed_message_in_image(image_path, secret_message)
            
            # Clear the message after embedding
            self.message_text.delete("1.0", tk.END)
            
            # Show success message
            messagebox.showinfo(
                "Success", 
                f"Message embedded successfully!\n\nSaved as: {output_path}", 
                parent=self.root
            )
            
            # Show embedded image preview
            self.show_image_preview(output_path)
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}", parent=self.root)
        finally:
            self.progress['value'] = 0
            
    def decode_message(self):
        # Password verification
        input_password = simpledialog.askstring(
            "Password Required", 
            "Enter password to decode message:", 
            parent=self.root, 
            show='*'
        )
        if input_password != self.PASSWORD:
            messagebox.showerror("Error", "Incorrect password!", parent=self.root)
            return
            
        image_path = self.image_entry.get()

        if not os.path.exists(image_path):
            messagebox.showerror("Error", "Please select a valid image file!", parent=self.root)
            return

        try:
            # Show processing animation
            self.animate_progress(0.01)  # Very fast progress
            
            # Decode the message
            decoded_message = decode_message_from_image(image_path)
            
            if decoded_message:
                # Show decoded message in a clean dialog
                decode_window = tk.Toplevel(self.root)
                decode_window.title("Decoded Message")
                decode_window.geometry("400x300")
                decode_window.resizable(False, False)
                
                text_frame = tk.Frame(decode_window, padx=10, pady=10)
                text_frame.pack(fill=tk.BOTH, expand=True)
                
                scrollbar = ttk.Scrollbar(text_frame)
                text = tk.Text(
                    text_frame, 
                    wrap=tk.WORD, 
                    font=("Roboto", 11), 
                    padx=10, 
                    pady=10,
                    yscrollcommand=scrollbar.set
                )
                scrollbar.config(command=text.yview)
                
                text.insert(tk.END, decoded_message)
                text.config(state=tk.DISABLED)
                
                text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
                
                # Show original image preview
                self.show_image_preview(image_path)
            else:
                messagebox.showerror("Error", "No hidden message found!", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}", parent=self.root)
        finally:
            self.progress['value'] = 0
            
    def animate_progress(self, speed):
        for i in range(101):
            self.progress['value'] = i
            self.progress.update()
            time.sleep(speed)

if __name__ == "__main__":
    root = tk.Tk()
    
    # Custom style configuration
    style = ttk.Style()
    style.theme_use('clam')
    
    # Configure progress bar style
    style.configure("blue.Horizontal.TProgressbar",
                   thickness=20,
                   troughcolor='#e0e0e0',
                   background='#4285f4',
                   troughrelief='flat',
                   bordercolor='#f5f5f5')
    
    app = SteganographyApp(root)
    root.mainloop()