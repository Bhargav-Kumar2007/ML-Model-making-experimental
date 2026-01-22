import pdfplumber
import tkinter as tk
from tkinter import filedialog

def select_pdf():
    root = tk.Tk()
    root.withdraw()  # Hide main window

    file_path = filedialog.askopenfilename(
        title="Select PDF File",
        filetypes=[("PDF Files", "*.pdf")]
    )
    return file_path

def read_pdf_to_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def main():
    pdf_path = select_pdf()

    if not pdf_path:
        print("No PDF selected. Exiting.")
        return

    output_name = input("Enter output text file name (without .txt): ")
    output_file = output_name + ".txt"

    extracted_text = read_pdf_to_text(pdf_path)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print(f"✅ Text successfully written to {output_file}")

if __name__ == "__main__":
    main()