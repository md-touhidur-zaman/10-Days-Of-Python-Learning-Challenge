import tkinter

window  = tkinter.Tk()

window.title("Explore Tkinter")

window.minsize(height=300, width=500)

my_label = tkinter.Label(text="Hello Tkinter", font=("arial", 24, "bold"))
my_label.pack()



window.mainloop()