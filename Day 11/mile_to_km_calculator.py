from tkinter import *

window = Tk()
window.title("Miles To Km Converter")
window.minsize(width=300,height= 100)
window.config(padx=20, pady=20)


def convert_miles_to_km():
    input_miles = float(miles_input.get())
    km = input_miles * 1.609
    converted_km_text.config(text=f"{km}")

miles_input = Entry()
miles_input.grid(column=1, row=0)

miles_label = Label(text="miles")
miles_label.grid(column=2, row=0)


isEqual_To_Label = Label(text="Is equal to")
isEqual_To_Label.grid(column=0, row=1)


converted_km_text = Label(text="0")
converted_km_text.grid(column=1, row=1)

km_label = Label(text="km")
km_label.grid(column=2, row=1)


calculate_button = Button(text="Calculate", command=convert_miles_to_km)
calculate_button.grid(column=1, row=2)





window.mainloop()