import tkinter as tk
from tkinter import ttk
from tkinter import *
import cv2
import PIL
from PIL import Image, ImageTk
import numpy as np
import sys
import csv

GLOBAL_WIDTH = 400
GLOBAL_HEIGHT = 800
RESIZE_WIDTH = 372
RESIZE_HEIGHT = 525
PLACEHOLDER_IMG = "PNGimages\\placeholder.png"
CARD_DIR = 'C:\\Mini_Projects\\PNGimagesIndex'
PLACEHOLDER_TEXT = "Who's there?"
CARD_INDEX_VAL = 8
SPANISH_TRANSLATION_INDEX = 2
GLOBAL_TEXT_HEIGHT = 12
GLOBAL_TEXT_WIDTH = 26
PAD_X = 3
PAD_Y= 5
PLACEHOLDER_IMG = "PNGimages\\placeholder.png"
STOCK_COLOR = "#b45f3f"
MATERIAL_COLOR = "#984487"
FUEL_COLOR = "#ac8032"
PSIONIC_COLOR = "#e47292"
WEAPON_COLOR = "#a14835"
RELIC_COLOR = "#76979d"
VOX_COLOR = "#9a6338"
RESOURCE_INDEX = 6

data = []
with open('arcsCardData.csv', 'r', encoding='utf8') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)
    for row in reader:
        data.append(row)

card_index = [x[CARD_INDEX_VAL] for x in data]


# window
window = tk.Tk()
window.title('Arcs Translation Buddy')
window.config(bg="#211A25")
window.geometry('1920x1080')

# title
# title_label = ttk.Label(master = window, text = 'Card Info', font= ('Calibri bold', 34))
# title_label.pack()

#Camera Capture
cap = cv2.VideoCapture('http://192.168.4.21:8080/video')

if (cap.isOpened() == False):
  print("Unable to read camera feed")
  quit

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
detector = cv2.QRCodeDetector()

def exitWindow():
    cap.release()
    cv2.destroyAllWindows()
    window.destroy()
    window.quit()
    
placeholdImg = (PhotoImage(file=PLACEHOLDER_IMG)).subsample(2,2)

class CardWidget:
    
    def __init__(self, parent, name, index):
        self.index = index
        
        # frame 
        self.frame = tk.Frame(master=parent, width=GLOBAL_WIDTH, height=GLOBAL_HEIGHT, background=STOCK_COLOR)

        # label and text
        self.label = tk.Label(master=self.frame, text = "Translation", font=('Arial bond', 24), background=STOCK_COLOR)
        self.translation = """ello luv."""
        self.text = tk.Text(self.frame, height=GLOBAL_TEXT_HEIGHT, width=GLOBAL_TEXT_WIDTH,font=('Arial', 25))

        # button and image
        self.card = placeholdImg
        self.button = tk.Button(self.frame, image=self.card, command=self.on_click)
        
        self.text.insert(tk.END, self.translation)
        self.label.pack()
        self.text.pack()
        self.button.pack()
        self.frame.pack(side=tk.LEFT, padx=PAD_X, pady=PAD_Y)
        
    def on_click(self):
        global missingCard
        global boughtCard
        self.text.delete(1.0, END)
        self.button.config(image=placeholdImg)
        boughtCard = cardIndexArr[self.index]
        cardIndexArr[self.index] = -1
        missingCard = True
        
    def __str__(self):
        return f"{self.index}"

    def changeBGColor(self, resource):
        color_map = {
            'Material': MATERIAL_COLOR,
            'Fuel': FUEL_COLOR,
            'Weapon': WEAPON_COLOR,
            'Psionic': PSIONIC_COLOR,
            'Relic': RELIC_COLOR,
            'N/A': VOX_COLOR
        }
        
        color = color_map.get(resource, STOCK_COLOR)
        if color:
            self.label.config(background=color)
            self.frame.config(background=color)
                
    
    def new_card(self, img, decoded_info, resource):
        self.changeBGColor(resource)
        self.card = img
        self.button.config(image=self.card)
        self.translation = decoded_info
        self.text.delete(1.0, END)
        self.text.insert(tk.END, self.translation)

    
card_widgets = []
for i, name in enumerate(['LM', 'CL', 'CR', 'RM']):
    card = CardWidget(window, name, i)
    card_widgets.append(card)


cardIndexArr = [-1, -1, -1, -1]
boughtCard = -1
missingCard = True

print(card_widgets[0].translation)

while True:
    ret, frame = cap.read()
        
    if not ret:
        print("Failed to grab frame.")
        break
    
   # webcam_canvas.itemconfig(webcam_imgContainer, image = frame)
    
    # Sharpen
    kernel = np.array([[0, -1, 0],
                       [-1, 7,-1],
                       [0, -1, 0]])
    
    #frame = cv2.filter2D(src=frame, ddepth=-1, kernel=kernel)
    
    # Fix contrast and brightness
    # alpha = 1.0 # Contrast control (1.0-3.0)
    # beta = -50 # Brightness control (0-100)
    # frame = cv2.convertScaleAbs(frame, alpha=alpha, beta=beta)
    
    cv2.normalize(frame, frame, 0, 255, cv2.NORM_MINMAX)
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    if ret:
        ret_qr, decoded_info_tuple, points, _ = detector.detectAndDecodeMulti(gray)
        if ret_qr:
            for s, p in zip(decoded_info_tuple, points):
                if s:
                    color = (0, 255, 0)
                else:
                    color = (0, 0, 255)
                frame = cv2.polylines(frame, [p.astype(int)], True, color, 8)
        cv2.imshow('regular', frame)
        #cv2.imshow('black n white', gray)
        
        
        decoded_index = ''
        if (isinstance(decoded_info_tuple, tuple)):
            if (decoded_info_tuple != '' and len(decoded_info_tuple) != 0):
                if (decoded_info_tuple[0] != ''):
                    decoded_index = int(decoded_info_tuple[0])
            
        if (missingCard and (decoded_index != '')):
            dupe = False
            for i in range(len(cardIndexArr)):
                if (decoded_index == boughtCard or cardIndexArr[i] == decoded_index):
                    dupe = True
                    break
            if dupe != True:
                for i in range(len(cardIndexArr)):
                    if (cardIndexArr[i] == -1):
                        for x in card_index:
                            if (int(x) == decoded_index):
                                decoded_info = data[decoded_index][SPANISH_TRANSLATION_INDEX]
                                cardResource = data[decoded_index][RESOURCE_INDEX]
                                cardIMG = Image.open(f'{CARD_DIR}\\{decoded_index}.png')
                                cardIMG = cardIMG.resize((RESIZE_WIDTH, RESIZE_HEIGHT), Image.Resampling.NEAREST)
                                cardIMG = ImageTk.PhotoImage(cardIMG)
                                break
                        card_widgets[i].new_card(cardIMG, decoded_info, cardResource)
                        cardIndexArr[i] = decoded_index
                        if i == 3:
                                missingCard = False
                        break
            
            
    if cv2.waitKey(1) & 0xFF == ord('q'):
        exitWindow()
   
    window.update()

window.mainloop()