import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Simple Calculator Application")
root.geometry("350x450")
root.resizable(True, True)

# Variable to store expression
expression = ""

# Function to update expression
def press(num):
    global expression
    if num == '%':
        expression += '/100'
    else:
        expression += str(num)
    equation.set(expression)

# Function to evaluate expression
def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("Error")
        expression = ""

# Backspace function
def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

# Clear function
def clear():
    global expression
    expression = ""
    equation.set("")

# StringVar to display input/output
equation = tk.StringVar()

# Entry field (Display)
entry_field = tk.Entry(
    root,
    textvariable=equation,
    font=('Arial', 35),
    bd=10,
    relief="sunken",
    justify='right'
)
entry_field.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Button styling
btn_font = ('Arial', 14)

# Buttons layout
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('00',4,1), ('.',4,2), ('+',4,3),
    ('%',5,0), ('C',5,1), ('⌫',5,2), ('=',5,3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "C":
        action = clear
    elif text == "=":
        action = equalpress
    elif text == "⌫":
        action = backspace
    else:
        action = lambda x=text: press(x)

    tk.Button(
        root,
        text=text,
        font=btn_font,
        padx=20,
        pady=20,
        command=action
    ).grid(row=row, column=col, sticky="nsew")

# Make grid responsive (IMPORTANT)
for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# Run application
root.mainloop()