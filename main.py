from tkinter import *
import time
import random

'''`
Formulas :-
WPM - (characters/5)/time [time in min]
Accuracy :-  ((characters typed - errors) / characters typed) * 100
'''
sentence_list = []

class changeWindow:
    def __init__(self, app):
        self.app = app
        self.radio_font = ("Comic Sans MS",15,'bold')
        self.font = ("Comic Sans MS",20,"bold")
        self.win = Toplevel()
        self.win.title("change")
        self.win.configure(bg='black')
        self.win.resizable(False, False)
        self.draw()
        self.win.grab_set()

    def draw(self):
        self.label = Label(self.win, text="Select Word Length", bg='black', fg='white', font=self.font)
        self.label.grid(row=0, column=0, padx=20, pady=20, columnspan=4)

        self.radio_value = StringVar()

        self.ten = Radiobutton(self.win, text="10", font=self.radio_font, bg='aqua', variable=self.radio_value, value='10', command=self.change_words)
        self.ten.grid(row=1, column=0, padx=15, pady=20)
        
        self.twenty_five = Radiobutton(self.win, text="25", font=self.radio_font, bg='aqua', variable=self.radio_value, value='25', command=self.change_words)
        self.twenty_five.grid(row=1, column=1, padx=15, pady=20)
        
        self.fifty = Radiobutton(self.win, text="50", font=self.radio_font, bg='aqua', variable=self.radio_value, value='50', command=self.change_words)
        self.fifty.grid(row=1, column=2, padx=15, pady=20)
        
        self.hundred = Radiobutton(self.win, text="100", font=self.radio_font, bg='aqua', variable=self.radio_value, value='100', command=self.change_words)
        self.hundred.grid(row=1, column=3, padx=15, pady=20)

    
    def change_words(self):
        global sentence_list
        self.word_length = self.radio_value.get()
        with open('para.txt', 'r') as f: self.para_txt = f.read()
        self.l = self.magic(self.para_txt, int(self.word_length))
        sentence_list = self.l
        self.win.destroy()
        self.app.custom_reset()
        self.app.entry.focus()

    def magic(self, s, no):
        words = s.split()
        return [' '.join(words[i:i+no]) for i in range(0, len(words)-no+1, no)]

class InfoWindow:
    def __init__(self):
        self.win = Toplevel()
        self.win.title("INFO")
        self.win.iconbitmap("icon.ico")
        self.win.resizable(False, False)
        self.win.configure(bg="black")
        self.draw()

    def draw(self):
        self.projectName = Label(self.win, text="PROJECT NAME :- ", font=("Helvetica",20), bg="black", fg="white")
        self.projectName.grid(row=0, column=0, padx=20, pady=20)
        
        self.devName = Label(self.win, text="DEVELOPER :- ", font=("Helvetica",20), bg="black", fg="white")
        self.devName.grid(row=1, column=0, padx=20, pady=20)
        
        self.projectName1 = Label(self.win, text="Typing Speed Test", font=("Georgia",20), bg="black", fg="gold")
        self.projectName1.grid(row=0, column=1, padx=20, pady=20)
        
        self.devName1 = Label(self.win, text="Aman Meena", font=("Georgia",20), bg="black", fg="aqua")
        self.devName1.grid(row=1, column=1, padx=20, pady=20)
        
        
        

class Window:
    def __init__(self, yeah):
        self.yeah = yeah
        # self.sentences = ['Try to type this if you can', 'Another try to type this sentence is here', 'Python is just cool as we can create cool things with it']
        self.words = 20
        self.runned = False
        self.errors = 0
        self.keys = 0
        self.last_text = ''
        self.job = None
        self.thread_running = False
        self.font = ("Comic Sans MS",20,"bold")
        with open('sent.txt', 'r') as f: self.temp_sentences = f.read().split('\n')
        self.sentences = self.createSent()
        self.choice = random.choice(self.sentences)
        self.temp_choice = self.temp_sentences[self.sentences.index(self.choice)]
        self.win = Tk()
        self.win.title("Typing Speed Test")
        self.win.configure(bg='black')
        self.win.resizable(False, False)
        self.win.iconbitmap('icon.ico')
        self.draw()
        if self.yeah:
            self.custom_reset()
        self.win.mainloop()

    def draw(self):
        self.sentence = Label(self.win, text=self.choice, fg='white', bg='black', font=self.font)
        self.sentence.grid(row=0, column=0, columnspan=3, padx=20, pady=20)

        self.entry_var = StringVar()
        self.entry = Entry(self.win, textvariable=self.entry_var, font=self.font, fg='black', bg='white', width=50)
        self.entry.grid(row=1, column=0, columnspan=3, padx=20, pady=20)
        self.entry.bind('<KeyRelease>', self.event)
        self.win.bind('<KeyRelease>', self.check)

        self.stats = Label(self.win, text="WPM - 00\nACCURACY - 00\nERRORS - 00", fg='white', bg='black', font=self.font)
        self.stats.grid(row=2, column=0, columnspan=3, padx=20, pady=20)

        self.reset_btn = Button(self.win, text="Reset", font=("Comic Sans MS",30), bg='gold', fg='red', command=self.reset)
        self.reset_btn.grid(row=3, column=0, padx=20, pady=20)

        self.change_btn = Button(self.win, text="Change", font=("Comic Sans MS",30), bg='aqua', fg='red', command=self.change)
        self.change_btn.grid(row=3, column=1, padx=20, pady=20)

        self.info_btn = Button(self.win, text="Info", font=("Comic Sans MS",30), bg='aqua', fg='red', command=self.info)
        self.info_btn.grid(row=3, column=2, padx=20, pady=20)
        
    def check(self, event):
        if event.keysym == 'Tab':
            self.reset()
            self.entry.focus()

    def info(self):
        InfoWindow()

    def event(self, event):
        if event.keysym != 'Tab':
            # count only newly typed characters, so Shift, arrows and Backspace are ignored
            text = self.entry.get()
            for i in range(len(self.last_text), len(text)):
                self.keys += 1
                if text[i] != self.temp_choice[i:i+1]:
                    self.errors += 1
            self.last_text = text

            if not self.runned and text:
                self.runned = True
                self.thread_running = True
                self.start_time = time.perf_counter()
                self.job = self.win.after(300, self.tick)

            if not self.sentence.cget('text').replace('\n', '').startswith(self.entry.get()):
                self.entry.config(fg='red')
            else:
                self.entry.config(fg='black')
            if self.entry.get() == self.temp_choice:
                self.entry.config(fg='green')
                self.update_stats()
                self.thread_running = False


    def tick(self):
        if self.thread_running:
            self.update_stats()
            self.job = self.win.after(300, self.tick)

    def update_stats(self):
        if self.keys:
            minutes = (time.perf_counter() - self.start_time) / 60
            wpm = round((len(self.entry.get()) / 5) / minutes, 2)
            accuracy = round(((self.keys - self.errors) / self.keys) * 100, 2)
            self.stats.config(text=f'WPM - {wpm}\n Accuracy - {accuracy}\n Errors - {self.errors}')


    def createSent(self):
        words = 10
        lst = []
        temp_str = ''
        for i in self.temp_sentences:
            temp = i.split(' ')
            for i in range(words,len(temp)+1,words):
                try:
                    temp[i] = temp[i] + '\n'
                except:
                    continue
            for i in temp:
                temp_str += i + ' '
            lst.append(temp_str)
            temp_str = ''

        return lst

    def reset(self):
        if self.job:
            self.win.after_cancel(self.job)
            self.job = None
        self.thread_running = False
        self.runned = False
        self.errors = 0
        self.keys = 0
        self.last_text = ''
        self.choice = random.choice(self.sentences)
        self.temp_choice = self.temp_sentences[self.sentences.index(self.choice)]
        self.sentence.config(text=self.choice)
        self.entry.delete(0, END)
        self.stats.config(text=f'WPM - 00\n Accuracy - 00\n Errors - 00')

    def change(self):
        global sentence_list
        self.new_class = changeWindow(self)
    
    def custom_reset(self):
        global sentence_list
        self.temp_sentences = sentence_list
        self.sentences = self.createSent()
        self.reset()


if __name__ == '__main__':
    Window(False)
