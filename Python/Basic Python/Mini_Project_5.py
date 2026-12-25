import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pypdf import PdfWriter


class PDFMergerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("700x450")
        self.root.minsize(650, 400)

        self.pdf_files = []
        self.create_widgets()

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding=15)
        main_frame.pack(fill="both", expand=True)

        ttk.Label(main_frame, text="Select PDF files to merge:").pack(anchor="w")

        self.file_listbox = tk.Listbox(main_frame, height=10, selectmode="extended")
        self.file_listbox.pack(fill="both", expand=True, pady=(6, 10))

        button_row = ttk.Frame(main_frame)
        button_row.pack(fill="x")

        ttk.Button(button_row, text="Add PDFs", command=self.add_pdfs).pack(side="left")
        ttk.Button(button_row, text="Remove Selected", command=self.remove_selected).pack(side="left", padx=(8, 0))
        ttk.Button(button_row, text="Clear All", command=self.clear_all).pack(side="left", padx=(8, 0))

        ttk.Label(main_frame, text="Output file:").pack(anchor="w", pady=(12, 4))
        self.output_var = tk.StringVar(value=os.path.join(os.path.expanduser("~"), "merged_pdf.pdf"))
        output_entry = ttk.Entry(main_frame, textvariable=self.output_var)
        output_entry.pack(fill="x")
        ttk.Button(main_frame, text="Choose output location", command=self.choose_output).pack(anchor="w", pady=(6, 10))

        ttk.Button(main_frame, text="Merge PDFs", command=self.merge_pdfs).pack(fill="x", pady=(8, 0))

    def add_pdfs(self):
        files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not files:
            return

        for file_path in files:
            if file_path not in self.pdf_files:
                self.pdf_files.append(file_path)
                self.file_listbox.insert(tk.END, file_path)

    def remove_selected(self):
        selected_indexes = list(self.file_listbox.curselection())
        for index in sorted(selected_indexes, reverse=True):
            self.file_listbox.delete(index)
            self.pdf_files.pop(index)

    def clear_all(self):
        self.pdf_files.clear()
        self.file_listbox.delete(0, tk.END)
        self.output_var.set("")

    def choose_output(self):
        output_path = filedialog.asksaveasfilename(
            title="Save merged PDF",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if output_path:
            self.output_var.set(output_path)

    def merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showwarning("No files", "Please add at least one PDF file.")
            return

        output_path = self.output_var.get().strip()
        if not output_path:
            messagebox.showwarning("No output", "Please choose an output file location.")
            return

        try:
            merger = PdfWriter()
            for pdf_path in self.pdf_files:
                merger.append(pdf_path)

            with open(output_path, "wb") as merged_file:
                merger.write(merged_file)

            merger.close()
            messagebox.showinfo("Success", f"PDFs merged successfully!\nSaved to:\n{output_path}")
        except Exception as error:
            messagebox.showerror("Error", f"Failed to merge PDFs.\n{error}")


def main():
    root = tk.Tk()
    PDFMergerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
