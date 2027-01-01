import tkinter #Is a visual library for the buttons

#Enivronment set up - 2D list. Separated so they can be referenced later in the code.
button_values = [
    ["AC", "+/-","%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
]

right_symbols = ["/", "*", "-", "+", "="] #Operations
top_symbols = ["AC", "+/-", "%"] #Functions

#This counts the number of rows and columns automatically
#Makes it easier to add buttons later on without having to change the number
row_count = len(button_values) #5
column_count = len(button_values[0]) #4

#Colours used - tkinter
colour_Picton_Blue = "#00BFFF"
colour_Malachite = "#32CD32"
colour_Seagull = "#87CEEB"
colour_Mint_Green = "#90EE90"
colour_white = "white"

#window setup
window = tkinter.Tk() #Creates the user window
window.title("Calculator =3")
window.resizable(False, False) #Makes the window unable to be resized

#Specifies the frame and label attributes
frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Frutiger", 45), background=colour_Picton_Blue, 
foreground=colour_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count): #Specifies what each button will look like and assigns specific attributes
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Frutiger", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_clicked(value))

        if value in top_symbols:
            button.config(foreground=colour_white, background=colour_Malachite)
        elif value in right_symbols:
               button.config(foreground=colour_white, background=colour_Seagull)
        else:
             button.config(foreground=colour_white, background=colour_Mint_Green)

        button.grid(row=row+1, column=column) #Creates the grid 

frame.pack()

#A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

def clear_all():
     global A, B, operator
     A = "0"
     operator = None
     B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator # All of these variables are now global

    if value in right_symbols:
         if value == "=":
              if A is not None and operator is not None:
                   B = label["text"]
                   numA = float(A)
                   numB = float(B)

                   if operator == "+":
                        label["text"] = remove_zero_decimal(numA + numB)
                   elif operator == "-":
                        label["text"] = remove_zero_decimal(numA - numB)
                   elif operator == "*":
                        label["text"] = remove_zero_decimal(numA * numB)
                   elif operator == "/":
                        label["text"] = remove_zero_decimal(numA / numB)

                   clear_all()
         elif value in "+-/*":
              if operator is None:
                   A = label["text"]
                   label["text"] = "0"
                   B = "0"

              operator = value

    elif value in top_symbols:
         if value == "AC":
              clear_all()
              label["text"] = "0"

         elif value == "+/-":
              result = float(label["text"]) * -1
              label["text"] = remove_zero_decimal(result)

         elif value == "%":
              result = float(label["text"]) / 100
              label["text"] = remove_zero_decimal(result)

    else: #digits or .
         if value == ".":
              if value not in label["text"]:
                   label["text"] += value
         elif value in "0123456789":
              if label["text"] == "0":
                   label["text"] = value
              else:
                   label["text"] += value
                   
#centers the window
window.update() #updates the window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")


window.mainloop() #Loops the window so it stays on