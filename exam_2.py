from tkinter import *
from PIL import ImageTk, Image
import pandas as pd
#window
root = Tk()
root.title('CCSU App')
root.geometry("500x500")
root.resizable(0, 0)
root.configure(bg='light blue')

#logo
img = Image.open('logo.PNG')

try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data_img = img.getdata()

newData = []
for item in data_img:
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent.png")

logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)

logoLabel = Label(root, image=logo, bg='light blue')
logoLabel.place(x=1, y=1)

#csv file
data = pd.read_csv("examfile.csv")

#results
lb = Label(root, justify="left", bg="light blue", anchor="w")
lb.place(x=130, y=150)

#buttons
def calender():
    df = pd.DataFrame(data, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))

def building():
    df = pd.DataFrame(data, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))

def faculty():
    df = pd.DataFrame(data, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))

#buttons
button1 = Button(root, text='Calendar', command=calender, bg="light green")
button1.place(x=50, y=110)

button2 = Button(root, text='Buildings', command=building, bg="light green")
button2.place(x=150, y=110)

button3 = Button(root, text='Faculty', command=faculty, bg="light green")
button3.place(x=250, y=110)

#part 2!!!

def school():
    df = pd.DataFrame({'Departments': ['Accounting', 'Finance', 'Management & Organization', 'Marketing',
            'Management Information Systems (MIS)', 'Business Analytics']})
    lb.config(text=df.to_string(index=False))


def mis():
    df = pd.DataFrame({'Courses': ['Intro to MIS', 'Database Management','Systems Analysis & Design', 'Business Analytics / Data Visualization', 'Network and Information Security', 'Project Management']})
    lb.config(text=df.to_string(index=False))
#more buttons
button4 = Button(root, text='School of Business', command=school, bg="light green")
button4.place(x=80, y=70)

button5 = Button(root, text='MIS Department', command=mis, bg="light green")
button5.place(x=250, y=70)


#run
root.mainloop()

