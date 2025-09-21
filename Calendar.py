import tkinter as tk
import calendar

def showCalendar():
    year = entry_1.get()
    if year.isdigit():
        year = int(year)
        calWindow = tk.Toplevel(window)
        calWindow.title(f'Calender - {year}')
        calData = calendar.calendar(year)

        calText = tk.Text(calWindow, wrap = 'none', font = ('Courier', 15))
        calText.insert(tk.END, calData)
        calText.pack(expand = True, fill = tk.BOTH)
    else:
        errorLabel = tk.Label(window, text = 'Please enter a valid year!', font = ('Verdana', 30))
        errorLabel.pack()

window = tk.Tk()
window.title('Calender App')
window.geometry('800x800')

label_1 = tk.Label(window, text = 'Calender App', font = ('Verdana', 30), fg = '#5653D4', bg = "#F97C52",  width = 400, height = 2)
label_1.pack()

label_2 = tk.Label(window, text = 'To show information, please enter a year.', font= ('Verdana', 11))
label_2.pack(pady = 20)

entry_1 = tk.Entry(window, font = ('Verdana', 30))
entry_1.pack()

label_3 = tk.Label(window, text = 'To show a show the calendar for that year, please press the SHOW CALENDAR button.', font = ('Verdana', 11))
label_3.pack(pady = 20)

button_1 = tk.Button(window, text = 'Show Calendar', font = ('Verdana', 20), fg = '#5653D4', command = showCalendar)
button_1.pack()

button_2 = tk.Button(window, text = 'Exit', font = ('Verdana', 20), fg = "#FF0000", command = window.destroy)
button_2.pack(pady = 20)

window.mainloop()
