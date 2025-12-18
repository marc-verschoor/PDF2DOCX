# Import Libraries
from pdf2docx import parse
from typing import Tuple
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import os

def convert_pdf2docx(input_file: str, output_file: str, pages: Tuple = None):
    """Converts pdf to docx"""
    if pages:
        pages = [int(i) for i in list(pages) if i.isnumeric()]
    result = parse(pdf_file=input_file,
                   docx_with_path=output_file, pages=pages)
    summary = {
        "File": input_file, "Pages": str(pages), "Output File": output_file
    }
    # Printing Summary
    print("## Summary ########################################################")
    print("\n".join("{}:{}".format(i, j) for i, j in summary.items()))
    print("###################################################################")
    return result

class PDF2DocxGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to DOCX Converter")
        self.root.geometry("600x250")
        self.root.resizable(False, False)
        
        # Selected file path
        self.selected_file = None
        
        # Create UI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="PDF to DOCX Converter", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=20)
        
        # File selection frame
        file_frame = tk.Frame(self.root)
        file_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.file_label = tk.Label(file_frame, text="No file selected", 
                                    fg="gray", anchor="w")
        self.file_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        select_btn = tk.Button(file_frame, text="Select PDF", 
                               command=self.select_file, 
                               bg="#4CAF50", fg="white", 
                               font=("Arial", 10, "bold"),
                               padx=20, pady=5)
        select_btn.pack(side=tk.RIGHT)
        
        # Output file info
        self.output_label = tk.Label(self.root, text="", 
                                      fg="blue", font=("Arial", 9))
        self.output_label.pack(pady=5)
        
        # Convert button
        self.convert_btn = tk.Button(self.root, text="Convert to DOCX", 
                                     command=self.convert_file,
                                     bg="#2196F3", fg="white",
                                     font=("Arial", 12, "bold"),
                                     padx=40, pady=10,
                                     state=tk.DISABLED)
        self.convert_btn.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(self.root, text="", 
                                      fg="green", font=("Arial", 9))
        self.status_label.pack(pady=5)
        
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Select a PDF file",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.selected_file = file_path
            file_name = os.path.basename(file_path)
            self.file_label.config(text=file_name, fg="black")
            
            # Generate output filename
            output_path = Path(file_path).with_suffix('.docx')
            self.output_label.config(text=f"Output: {output_path.name}")
            
            # Enable convert button
            self.convert_btn.config(state=tk.NORMAL)
            self.status_label.config(text="")
            
    def convert_file(self):
        if not self.selected_file:
            messagebox.showerror("Error", "Please select a PDF file first!")
            return
            
        # Generate output filename
        input_path = Path(self.selected_file)
        output_path = input_path.with_suffix('.docx')
        
        # Check if output file already exists
        if output_path.exists():
            response = messagebox.askyesno(
                "File Exists",
                f"The file '{output_path.name}' already exists.\n\n"
                "Do you want to overwrite it?"
            )
            if not response:
                self.status_label.config(text="Conversion cancelled", fg="orange")
                return
        
        # Perform conversion
        try:
            self.status_label.config(text="Converting... Please wait", fg="blue")
            self.root.update()
            
            convert_pdf2docx(str(input_path), str(output_path))
            
            messagebox.showinfo("Success", 
                               f"PDF converted successfully!\n\n"
                               f"Saved to:\n{output_path}")
            self.status_label.config(text="Conversion completed successfully!", 
                                    fg="green")
            
        except Exception as e:
            messagebox.showerror("Error", 
                                f"An error occurred during conversion:\n\n{str(e)}")
            self.status_label.config(text="Conversion failed", fg="red")

def main():
    root = tk.Tk()
    app = PDF2DocxGUI(root)
    root.mainloop()

if __name__ == "__main__":
    import sys
    
    # If command line arguments provided, use CLI mode
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        convert_pdf2docx(input_file, output_file)
    else:
        # Otherwise, launch GUI
        main()
