import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import re

root = tk.Tk()
root.title("")
root.geometry("830x600")
wdth = 830
hgth = 430
root.minsize(width=wdth,height=hgth)

left_frame = tk.Frame(root, width=wdth, height=hgth)
left_frame.place(x=0, y=0, width=wdth, height=hgth)

right_frame = tk.Frame(root, width=wdth, height=hgth)
right_frame.place(x=400, y=0, width=430, height=hgth)

bottom_frame = tk.Frame(root,width=wdth,height=200)
bottom_frame.place(x=0, y=430)

matrixFrame = tk.Frame(right_frame)
matrixFrame.pack(side="top", anchor="n",pady=15)
matrixFrame.pack_propagate(False)

alphabetEng = [
            ['A', 'B', 'C', 'D', 'E'],
            ['F', 'G', 'H', 'I', 'K'],  #I = J
            ['L', 'M', 'N', 'O', 'P'],
            ['Q', 'R', 'S', 'T', 'U'],
            ['V', 'W', 'X', 'Y', 'Z']
        ]
alphabetUa = [
            ['А', 'Б', 'В', 'Г', 'Ґ', 'Д'],
            ['Е', 'Є', 'Ж', 'З', 'И', 'І'],
            ['Ї', 'Й', 'К', 'Л', 'М', 'Н'],
            ['О', 'П', 'Р', 'С', 'Т', 'У'],
            ['Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ'],
            ['Ь', 'Ю', 'Я', '*', '_', '-']
        ]

def encode():

    textToEncode = inputBox.get("1.0", "end-1c").upper()
    guigeBox.config(state="normal")
    guigeBox.delete("1.0", "end")
    encodedText = []
    
    langInd=lang.get()
    if(langInd=="English"):
        alphabet = alphabetEng
        textToEncode =textToEncode.replace("J","I")
        guigeBox.insert("end","Обрано англійський алфавіт шифрування.\n")
    else:
        alphabet = alphabetUa
        guigeBox.insert("end","Обрано український алфавіт шифрування.\n")
    
    show_matrix(alphabet)

    words =  re.split(r'[,\s;]+', textToEncode)

    guigeBox.insert("end",f"Розіб'ємо текст на слова по пробілам. Знайдені слова:{words}\n")
    guigeBox.insert("end","Для кожного слова знайдемо матричну координату для кожного символу:\n")
    numLineWords =[]
    for word in words:
        codeX =[] 
        codeY =[]
        leters =[]
        for char in word:
            for i in range(len(alphabet)):
                for j in range(len(alphabet[i])):
                    if alphabet[i][j] == char:
                        leters.append(char)
                        codeX.append(i+1)
                        codeY.append(j+1)
                        break

        for l, x, y in zip(leters, codeX, codeY):
            line = f"{str(l).ljust(8)}{str(x).ljust(4)}{str(y)}\n"
            guigeBox.insert("end", line)
        guigeBox.insert("end", "\n")
        numLineWords.append(codeX + codeY)
        
    guigeBox.insert("end", f"Об'єднаємо координати в одну числову послідовність для кожного слова:{numLineWords}\n")

    encodedNumLineWords =[]
    guigeBox.insert("end", "Розіб'ємо послідовність для кожного слова на пари чисел:\n")
    for numLine in numLineWords:
        numWord=[]
        for i in range(0, len(numLine), 2):
            pair = numLine[i:i+2] 
            numWord.append(pair)
        guigeBox.insert("end", f"{numWord}\n")
        encodedNumLineWords.append(numWord)

    guigeBox.insert("end", f"Визначаємо нові літери по отрманим матричним координатам:\n")
    for decodedNumLine in encodedNumLineWords:
        decodedWord =[]
        for pair in decodedNumLine:
            row = int(pair[0]) - 1
            col = int(pair[1]) - 1
            decodedWord.append(alphabet[row][col])
        guigeBox.insert("end", f"{decodedWord}\n")
        encodedText.append("".join(decodedWord))

    guigeBox.insert("end", "Об'єднуємо слова у вихідний текст.\n")
    guigeBox.config(state="disabled")
    outputBox.delete("1.0", "end")
    outputBox.insert("1.0", " ".join(encodedText))



def decode():
    textToDecode = outputBox.get("1.0", "end-1c").strip().upper()
    guigeBox.config(state="normal")
    guigeBox.delete("1.0", "end")
    decodedText = []

    langInd=lang.get()
    if(langInd=="English"):
        alphabet = alphabetEng
        textToDecode =textToDecode.replace("J","I")
        guigeBox.insert("end","Обрано англійський алфавіт шифрування.\n")
    else:
        alphabet = alphabetUa
        guigeBox.insert("end","Обрано український алфавіт шифрування.\n")

    show_matrix(alphabet)

    words = textToDecode.split(" ")

    numLineWords =[]
    guigeBox.insert("end",f"Розіб'ємо текст на слова по пробілам. Знайдені слова:{words}\n")
    guigeBox.insert("end","Для кожного слова знайдемо матричну координату для кожного символу:\n")
    for word in words:
        codeX =[] 
        codeY =[]
        leters =[]
        for char in word:
            for i in range(len(alphabet)):
                for j in range(len(alphabet[i])):
                    if alphabet[i][j] == char:
                        leters.append(char)
                        codeX.append(i+1)
                        codeY.append(j+1)
                        break
        for l, x, y in zip(leters, codeX, codeY):
            line = f"{str(l).ljust(8)}{str(x).ljust(4)}{str(y)}\n"
            guigeBox.insert("end", line)
        guigeBox.insert("end", "\n")

        numLine =[]
        for i in range(len(codeX)):
            numLine.append([codeX[i], codeY[i]])
        numLineWords.append(numLine)

    guigeBox.insert("end", f"Об'єднаємо координати в пари для кожного слова:\n")
    for nL in numLineWords:
        guigeBox.insert("end",f"{nL}\n")

    encodedLines = []
    guigeBox.insert("end", "Об'єднаємо координати в одну числову послідовність для кожного слова:\n")
    for word in numLineWords:
        encodedWord = "".join([f"{pair[0]}{pair[1]}" for pair in word])
        encodedLines.append(encodedWord)
        guigeBox.insert("end",f"{encodedWord}\n")     

    for decodedNumLine in encodedLines:
        decodedWord =[]
        codeX =[]
        codeY=[]
        wordLength = len(decodedNumLine) // 2
        guigeBox.insert("end", "Знаходимо середину послідовності, ділимо її на дві частини та формуємо нові координати:\n")
        for i in range(wordLength):
            row = int(decodedNumLine[i]) - 1
            col = int(decodedNumLine[i+wordLength]) - 1
            codeX.append(row+1)
            codeY.append(col+1)
            decodedWord.append(alphabet[row][col])
        decodedText.append("".join(decodedWord))
        guigeBox.insert("end", f"{codeX}\n")
        guigeBox.insert("end", f"{codeY}\n")
        guigeBox.insert("end", f"Визначаємо нові літери по отрманим матричним координатам:\n")
        guigeBox.insert("end", f"{decodedText}\n")


    guigeBox.insert("end", "Об'єднуємо слова у вихідний текст.\n")
    guigeBox.config(state="disabled")
    inputBox.delete("1.0", "end")
    inputBox.insert("1.0", " ".join(decodedText))


def show_matrix(alphabet):
    global labels, row_labels, col_labels

    labels = []
    row_labels = []
    col_labels = []

    for widget in matrixFrame.winfo_children():
        widget.destroy()

    for j in range(len(alphabet[0])+1):
        lbl =  tk.Label(matrixFrame, text=str(j), width=5, height=2, borderwidth=1, relief="solid", font=("Arial", 14),background='lightgrey')
        lbl.grid(row=0, column=j)
        col_labels.append(lbl) 

    for i, row_vals in enumerate(alphabet):
        lbl_index = tk.Label(matrixFrame, text=str(i+1), width=5, height=2, borderwidth=1, relief="solid", font=("Arial", 14),background='lightgrey')
        lbl_index.grid(row=i+1, column=0)
        row_labels.append(lbl_index)

        row = []
        for j, val in enumerate(row_vals):
            lbl = tk.Label(matrixFrame, text=str(val), width=5, height=2, borderwidth=1, relief="solid", font=("Arial", 14),background='white')
            lbl.grid(row=i+1, column=j+1,padx=0, pady=0)
            row.append(lbl)
        labels.append(row)



startLabel = tk.Label(left_frame,text=" Шифрування методом Полібія",font=("Arial", 20)).pack(side="left", anchor="n")
langlabel = tk.Label(left_frame,text="Оберіть алфавіт шифрування:",font=("Arial", 10)).place(x=20,y=50)

lang = ttk.Combobox(left_frame,values=["English", "Українська"], state="readonly")
lang.current(1)
lang.place(x=230,y=50)


inputLabel = tk.Label(left_frame,text="Введіть текст для шифрування:",font=("Arial", 10)).place(x=20,y=80)
inputBox = tk.Text(left_frame, width=45,height=5)
inputBox.place(x=20,y=110)

btnEncode = tk.Button(left_frame, text="Зашифрувати", command=encode)
btnEncode.place(x=160, y=205)

btnDecode = tk.Button(left_frame, text="Розшифрувати", command=decode)
btnDecode.place(x=160, y=365)

outputLabel = tk.Label(left_frame,text="Зашифрований текст:",font=("Arial", 10)).place(x=20,y=240)
outputBox= tk.Text(left_frame, width=45,height=5)
outputBox.place(x=20,y=270)

guideLabel = tk.Label(bottom_frame,text="Методика роботи алгоритму шифрування:",font=("Arial", 10)).place(x = 20)
guigeBox = tk.Text(bottom_frame,width=94,height=7,state="disabled")
guigeBox.place(x=20, y=30)
root.mainloop()