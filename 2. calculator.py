import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen_var.set(result)
        except Exception:
            screen_var.set("Error")
    elif text == "C":
        screen_var.set("")
    else:
        screen_var.set(screen_var.get() + text)

# Create window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# Display
screen_var = tk.StringVar()
screen = tk.Entry(root, textvar=screen_var, font="Arial 20 bold", bd=10, insertwidth=2, relief="ridge", justify="right")
screen.pack(fill="both", ipadx=8, pady=10, padx=10)

# Button layout
button_texts = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

for row in button_texts:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for text in row:
        b = tk.Button(frame, text=text, font="Arial 18 bold", relief="ridge", border=2)
        b.pack(side="left", expand=True, fill="both")
        b.bind("<Button-1>", click)

root.mainloop()