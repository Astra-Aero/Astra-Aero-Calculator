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
foreground=colour_white, anchor="e")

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

def button_clicked(value):
    pass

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