import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pypdf import PdfReader, PdfWriter

class PDFMergerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger Tool")
        self.root.geometry("550x400")
        self.root.resizable(False, False)
        self.pdf_files = []

        ttk.Label(root, text="📄 PDF Merger", font=("Helvetica", 18, "bold")).pack(pady=10)
        ttk.Label(root, text="Add as many PDF files as you want, then merge them into one!", wraplength=500).pack()

        frame = ttk.Frame(root)
        frame.pack(pady=10, fill="x", padx=20)

        self.listbox = tk.Listbox(frame, height=10, selectmode=tk.SINGLE)
        self.listbox.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.listbox.config(yscrollcommand=scrollbar.set)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=10)

        ttk.Button(button_frame, text="➕ Add PDF Files", command=self.add_files).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="❌ Remove Selected", command=self.remove_selected).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="🧩 Merge and Save", command=self.merge_and_save).grid(row=0, column=2, padx=5)
        ttk.Button(button_frame, text="🚪 Exit", command=root.quit).grid(row=0, column=3, padx=5)

    def add_files(self):
        files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF Files", "*.pdf")]
        )
        for f in files:
            if f not in self.pdf_files:
                self.pdf_files.append(f)
                self.listbox.insert(tk.END, f.split("/")[-1])

    def remove_selected(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("No selection", "Please select a file to remove.")
            return
        index = selection[0]
        self.listbox.delete(index)
        del self.pdf_files[index]

    def merge_and_save(self):
        if len(self.pdf_files) < 2:
            messagebox.showerror("Error", "Please add at least two PDF files.")
            return

        save_path = filedialog.asksaveasfilename(
            title="Save Merged PDF As",
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if not save_path:
            return

        try:
            writer = PdfWriter()

            for pdf_path in self.pdf_files:
                reader = PdfReader(pdf_path, strict=False)
                for page in reader.pages:
                    writer.add_page(page)

            with open(save_path, "wb") as f_out:
                writer.write(f_out)

            messagebox.showinfo("Success", f"Merged PDF saved successfully at:\n{save_path}")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerApp(root)
    root.mainloop()
