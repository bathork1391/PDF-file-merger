import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfMerger

def merge_pdfs_gui():
    merger = PdfMerger()
    selected_files = []

    def select_files():
        files = filedialog.askopenfilenames(
            title="Select up to 5 PDF files",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if files:
            if len(files) > 5:
                messagebox.showwarning("Limit Exceeded", "You can select up to 5 files only.")
                return
            selected_files.clear()
            selected_files.extend(files)
            files_label.config(text="\n".join(selected_files))

    def merge_and_save():
        if len(selected_files) < 2:
            messagebox.showerror("Error", "Please select at least two PDF files to merge.")
            return

        output_name = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")],
            title="Save merged PDF as"
        )
        if not output_name:
            return

        try:
            for pdf in selected_files:
                merger.append(pdf)
            merger.write(output_name)
            merger.close()
            messagebox.showinfo("Success", f"Merged PDF saved as:\n{output_name}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # GUI setup
    root = tk.Tk()
    root.title("PDF Merger")
    root.geometry("400x300")
    root.resizable(False, False)

    tk.Label(root, text="PDF Merger", font=("Helvetica", 16, "bold")).pack(pady=10)
    tk.Label(root, text="Select up to 5 PDF files to merge", font=("Helvetica", 10)).pack()

    tk.Button(root, text="Browse Files", command=select_files, width=20).pack(pady=10)

    files_label = tk.Label(root, text="No files selected", wraplength=380, justify="left", fg="gray")
    files_label.pack(pady=5)

    tk.Button(root, text="Merge and Save", command=merge_and_save, width=20, bg="#4CAF50", fg="white").pack(pady=15)
    tk.Button(root, text="Exit", command=root.destroy, width=10, bg="#f44336", fg="white").pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    merge_pdfs_gui()
