from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import random

english_arabic_dict = {
    "hello": "مرحبا",
    "thank you": "شكرا",
    "goodbye": "وداعا",
    "please": "من فضلك",
    "yes": "نعم",
    "no": "لا",
    "water": "ماء",
    "food": "طعام",
    "friend": "صديق",
    "love": "حب",
    "book": "كتاب",
    "house": "بيت",
    "car": "سيارة",
    "school": "مدرسة",
    "work": "عمل",
    "family": "عائلة",
    "happy": "سعيد",
    "sad": "حزين",
    "big": "كبير",
    "small": "صغير",
    "morning": "صباح",
    "night": "ليل",
    "city": "مدينة",
    "country": "بلد",
    "music": "موسيقى",
    "computer": "حاسوب",
    "phone": "هاتف",
    "tree": "شجرة",
    "river": "نهر",
    "mountain": "جبل",
    "sun": "شمس",
    "moon": "قمر",
    "star": "نجم",
    "child": "طفل",
    "doctor": "طبيب",
    "teacher": "معلم",
    "student": "طالب",
    "market": "سوق",
    "bread": "خبز",
    "milk": "حليب",
    "coffee": "قهوة",
    "tea": "شاي",
    "rain": "مطر",
    "snow": "ثلج",
    "hot": "حار",
    "cold": "بارد",
    "fast": "سريع",
    "slow": "بطيء",
}

words = list(english_arabic_dict.keys())

score = 0

def open_new_window():
    global entry, word, btn
    word = random.choice(words)
    first = Toplevel(root)
    first.resizable(0, 0)
    first.geometry("250x100")
    label = Label(first, text=f"What is the meaning of {word.title()}?", font="Calibre 10 bold")
    entry = ttk.Entry(first, justify="right")
    btn = ttk.Button(first, text="Submit Response", command=english)
    label.pack()
    entry.pack(pady=10)
    btn.pack()

def kill():
    root.destroy()

def english():
    global score
    text = entry.get().strip()
    if not text:
        message = messagebox.showerror(title="Error", message="No entry was given")
        entry.focus_set()
        return

    if text in ['q', 'Q']:
        message = messagebox.showinfo(title="Good job", message=f"You have memorized {score} words")
        exit()
    
    if text == english_arabic_dict[word]:
        score += 1
        if score < 5:
            message = messagebox.showinfo(title="Good job", message=f"That is Correct. You have memorized {score} words")
            open_new_window()
        elif score == 5:
            message = messagebox.showinfo(title="Good job", message=f"Great job, you have completed your daily goal. You have memorized {score} words")
            kill()
    else:
        score = score
        message = messagebox.showinfo(title="Incorrect", message=f"No, the correct meaning is {english_arabic_dict[word]}")
        open_new_window()

root = Tk()
root.title("Learn")
root.geometry("200x80")
root.resizable(False, False)

label = Label(root, text="Welcome to Learning English", font="Calibre 10 bold")
label.pack()

start = ttk.Button(root, text="Start your daily task",command=open_new_window)
start.pack(pady=10)

btn = ttk.Button(root, text="Submit response", command=english)

root.mainloop()