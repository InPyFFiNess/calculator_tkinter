import tkinter as tk
import math

root = tk.Tk()
root.title("Калькулятор")
root.geometry("350x450")

expression = ""
display_text = ""

def update_display():
    global display_text
    if expression:
        display_text = expression
        display_text = display_text.replace('*', ' × ')
        display_text = display_text.replace('/', ' ÷ ')
        display_label.config(text=display_text[:30])
    else:
        display_label.config(text="0")

def button_click(value):
    global expression
    
    if value == "C":
        expression = ""
        update_display()
        
    elif value == "⌫":
        expression = expression[:-1]
        update_display()
        
    elif value == "=":
        try:
            calc_expr = expression.replace('×', '*').replace('÷', '/')
            calc_expr = calc_expr.replace('sin', 'math.sin')
            calc_expr = calc_expr.replace('cos', 'math.cos')
            calc_expr = calc_expr.replace('tan', 'math.tan')
            calc_expr = calc_expr.replace('√', 'math.sqrt')
            
            result = eval(calc_expr, {"math": math})
            expression = str(result)
            display_label.config(text=str(result))
        except:
            display_label.config(text="Ошибка")
            expression = ""
            
    elif value in ["sin", "cos", "tan", "√"]:
        expression += value + "("
        update_display()
        
    elif value == "π":
        expression += str(math.pi)
        update_display()
        
    elif value == "()":
        if expression.count("(") > expression.count(")"):
            expression += ")"
        else:
            expression += "("
        update_display()
        
    else:
        if expression == "0" and value not in ['+', '-', '*', '/']:
            expression = value
        else:
            expression += value
        update_display()

display_label = tk.Label(
    root,
    text="0",
    anchor="e",
    bg="#f0f0f0",
    fg="black",
    font=("Arial", 20),
    height=2,
    relief="flat"
)
display_label.pack(fill="x", padx=10, pady=10)

buttons_frame = tk.Frame(root)
buttons_frame.pack(fill="both", expand=True, padx=10, pady=10)

buttons_config = [
    [("sin", "lightblue"), ("cos", "lightblue"), ("tan", "lightblue"), ("√", "lightblue"), ("π", "lightblue")],

    [("7", "#e0e0e0"), ("8", "#e0e0e0"), ("9", "#e0e0e0"), ("/", "#ffcc80")],
    
    [("4", "#e0e0e0"), ("5", "#e0e0e0"), ("6", "#e0e0e0"), ("*", "#ffcc80")],

    [("1", "#e0e0e0"), ("2", "#e0e0e0"), ("3", "#e0e0e0"), ("-", "#ffcc80")],

    [("0", "#e0e0e0"), (".", "#e0e0e0"), ("=", "#81c784"), ("+", "#ffcc80")],

    [("C", "#ff8a80"), ("⌫", "#ff8a80"), ("()", "lightblue")]
]

for i, row in enumerate(buttons_config):
    for j, (text, color) in enumerate(row):
        if i == 5:
            col_span = 2
            width = 15
        else:
            col_span = 1
            width = 7
            
        btn = tk.Button(
            buttons_frame,
            text=text,
            font=("Arial", 12),
            bg=color,
            fg="black" if color != "#ff8a80" else "white",
            width=width,
            height=2,
            relief="flat",
            bd=1,
            command=lambda t=text: button_click(t)
        )
        
        if i == 5:
            if text == "C":
                btn.grid(row=i, column=0, columnspan=2, sticky="nsew", padx=2, pady=2)
            elif text == "⌫":
                btn.grid(row=i, column=2, columnspan=2, sticky="nsew", padx=2, pady=2)
            else:
                btn.grid(row=i, column=4, columnspan=1, sticky="nsew", padx=2, pady=2)
        else:
            btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)

for i in range(6):
    buttons_frame.rowconfigure(i, weight=1)
for i in range(5):
    buttons_frame.columnconfigure(i, weight=1)

def on_key_press(event):
    key = event.char
    if key in '0123456789+-*/.=':
        button_click(key)
    elif key == '\r':
        button_click('=')
    elif key == '\x08':
        button_click('⌫')
    elif key == '\x1b':
        button_click('C')

root.bind('<Key>', on_key_press)

root.mainloop()