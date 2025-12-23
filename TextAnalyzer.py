import tkinter as tk
from tkinter import messagebox


def count_text():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    num_chars = len(text)
    num_words = len(text.split())
    num_sentences = text.count('.') + text.count('!') + text.count('?')
    num_paragraphs = text.count('\n') + 1

    result_label.config(text=f"Characters: {num_chars}\n"
                             f"Words: {num_words}\n"
                             f"Sentences: {num_sentences}\n"
                             f"Paragraphs: {num_paragraphs}")


def clear_text():
    text_box.delete("1.0", tk.END)
    result_label.config(text="")


# Main window
root = tk.Tk()
root.title("TextAnalyzer")
root.geometry("450x450")
root.configure(bg="#1e1e1e")  # dark background

root.iconphoto(False,
               tk.PhotoImage(file="text-file_icon-icons.com_73377.png"))

# Text Box
text_box = tk.Text(root, height=10, width=50, bg="#2e2e2e", fg="#ffffff", insertbackground="white")
text_box.pack(pady=10)

# Count button
count_button = tk.Button(root, text="Count", command=count_text, bg="#ff4c4c", fg="white", activebackground="#ff6c6c")
count_button.pack(pady=5)

# Clear button
clear_button = tk.Button(root, text="Clear", command=clear_text, bg="#4c6cff", fg="white", activebackground="#6c8cff")
clear_button.pack(pady=5)

# Result label
result_label = tk.Label(root, text="", justify="left", bg="#1e1e1e", fg="#ffffff", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
