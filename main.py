from groq import Groq
import tkinter as tk
from tkinter import scrolledtext


root = tk.Tk()
root.geometry("700x500")
root.title("Rant Generator")
root.configure(bg="#0f172a")

client = Groq(api_key="Your api")

values = ["Use bad words", "Don't use bad words"]
choice_var = tk.StringVar(value=values[0])


def get_info():
    user_input = input_box.get("1.0", tk.END).strip()
    choice = choice_var.get()

    if not user_input:
        return

    if choice == "Use bad words":
        prompt = f"Give me an insane funny rant. What happened: {user_input}. Use bad words and slang. Use a lot of bad words like (fucking, shit, damn). Donot use complex words tho. Keep it simple"
    else:
        prompt = f"Give me an insane funny rant. What happened: {user_input}. No bad words but use slang. Donot use complex words. Keep it simple"

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    rant = response.choices[0].message.content

    
    rant_window = tk.Toplevel(root)
    rant_window.geometry("700x500")
    rant_window.title("Your Rant")
    rant_window.configure(bg="#020617")

    tk.Label(
        rant_window,
        text="Your Rant:",
        font=("Segoe UI", 16, "bold"),
        bg="#020617",
        fg="#38bdf8"
    ).pack(anchor="w", padx=10, pady=10)

    output_box = scrolledtext.ScrolledText(
        rant_window,
        wrap=tk.WORD,
        font=("Segoe UI", 12),
        bg="#0f172a",
        fg="white",
        insertbackground="white"
    )
    output_box.pack(fill="both", expand=True, padx=10, pady=10)
    output_box.insert(tk.END, rant)
    output_box.config(state="disabled")



tk.Label(
    root,
    text="What happened?",
    font=("Segoe UI", 18, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
).pack(anchor="w", padx=15, pady=10)


input_box = tk.Text(
    root,
    height=5,
    font=("Segoe UI", 12),
    bg="#020617",
    fg="white",
    insertbackground="white"
)
input_box.pack(fill="x", padx=15, pady=10)


for v in values:
    tk.Radiobutton(
        root,
        text=v,
        variable=choice_var,
        value=v,
        font=("Segoe UI", 12, "bold"),
        bg="#0f172a",
        fg="white",
        selectcolor="#1e293b",
        activebackground="#0f172a",
        activeforeground="white"
    ).pack(anchor="w", padx=20, pady=5)


tk.Button(
    root,
    text="Generate Rant ",
    command=get_info,
    font=("Segoe UI", 14, "bold"),
    bg="#38bdf8",
    fg="black",
    padx=10,
    pady=5
).pack(pady=20)

root.mainloop()