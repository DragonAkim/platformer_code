from tkinter import *
from keyboard import *
from time import *
from math import *
from win32api import *
import pygame as p

from filepro import *

mousex = 0
mousey = 0
click_ = False

windows = Tk()
windows.title('parcour')
windows.geometry('0x0')

c = Canvas(windows, width=1350, height=690)
c.pack(anchor='w')

p.mixer.init()

clock = p.time.Clock()

levels = {
    '1':[],
    '2':[],
    '3':[]
}

def mouse_update():
    global mousex, mousey
    mousex = windows.winfo_pointerx() - windows.winfo_rootx()
    mousey = windows.winfo_pointery() - windows.winfo_rooty()

def playsound(soundfile):
    p.mixer.music.load(soundfile)
    p.mixer.music.play(loops=0)


fps = 1
Time_ = time()
xmove = 0
ymove = 0
x = 200
y = 200
Len = 20
Wid = 20
blockx = []
blocky = []
blocklen = []
blockwid = []
blocktype = []
blockname = []
blockcol = []
maxspeed = 3
col_ = True
screen = 0
level = 1

def line(x1, y1, x2, y2, Fill):
    if Fill == '':
        c.create_line(x1, y1, x2, y2, fill='#000000')
    else:
        c.create_line(x1, y1, x2, y2, fill=f'{Fill}')

def square(x1, y1, x2, y2, Fill, out):
    c.create_rectangle(x1, y1, x2, y2, outline=out, fill=Fill)

def collision(xpos, ypos, x1, y1, x2, y2, length, width):
    if xpos < x2 and xpos + length > x1:
        if ypos < y2 and ypos + width > y1:
            return(True)
        else: 
            return(False)
    else: 
        return(False)

def col(type):
    if len(blockx) == 0 or not col_:
        return [False, None]
    else:
        for i in range(len(blockx)):
            if collision(x, y, blockx[i], blocky[i], blockx[i] + blocklen[i], blocky[i] + blockwid[i], Len, Wid):
                if blocktype[i] == type:
                    return [True, blockname[i]]
        return [False, None]
    
def pllw(name): # player lower; checks if a player's highest spot is under an obstacle
    index = None
    for i in range(len(blockname)):
        if blockname[i] == name:
            index = i
            break
    if index == None:
        return False
    if y + Wid >= blocky[index] + blockwid[index]:
        return True
    else:
        return False
def plhe(name): # player higher; checks if a player's lowest spot is over an obstacle
    index = None
    for i in range(len(blockname)):
        if blockname[i] == name:
            index = i
            break
    if index == None:
        return False
    if y <= blocky[index]:
        return True
    else:
        return False
def pllf(name): # player left; checks if the player is on the left side of an obstacle
    index = None
    for i in range(len(blockname)):
        if blockname[i] == name:
            index = i
            break
    if index == None:
        return False
    if x <= blockx[index]:
        return True
    else:
        return False
def plrt(name): # player right; checks if the player is on the right side of an obstacle
    index = None
    for i in range(len(blockname)):
        if blockname[i] == name:
            index = i
            break
    if index == None:
        return False
    if x >= blockx[index] + blocklen[index]:
        return True
    else:
        return False
    
def createblock(x, y, len, wid, type, name, fill, out):
    global blockx, blocky, blocklen, blockwid, blocktype, blockname, blockcol
    blockx.append(x)
    blocky.append(y)
    blocklen.append(len)
    blockwid.append(wid)
    blocktype.append(type)
    blockname.append(name)
    blockcol.append([fill, out])

createblock(100, 250, 150, 50, 'block', 'block1', None, '#000000')
createblock(275, 150, 150, 50, 'block', 'block2', None, 'black')
createblock(400, 600, 300, 50, 'block', 'block3', None, 'black')
createblock(550, 500, 30, 30, 'block', 'block4', None, 'black')
createblock(600, 550, 30, 30, 'danger', 'danger1', None, '#ff0000')
print(blockx, blocky, blocklen, blockwid, blocktype, blockname, blockcol)

titlesize = 0
land = 0
dead = 0

while 1:
    Time_ = time()

    c.delete("all")

    square(5, 5, 1350, 690, None, '#000000')
    if screen == 0:

        titlesize += 0.05
        c.create_text(675, 200, fill="#7BFF00", text='Parcour!', font=f'Verdana {round((cos(titlesize) + 3) * 25)}')
        if collision(mousex,mousey,645,385,705,415,0,0):
            if click_:
                screen = 1
            else:
                square(645,385,705,415,"#7BFF00",'black')
                c.create_text(675, 400, fill='black', text="play", font="Verdana 10")
        else:
            square(645,385,705,415,None,'black')
            c.create_text(675, 400, fill='black', text="play", font="Verdana 10")

    elif screen == 1:

        c.create_text(675, 50, text='levels', fill='black', font='Verdana 20')
        if level >= 1:
            if click_ and collision(mousex,mousey,90,90,110,110,0,0):
                screen = 2
            else:
                square(90,90,110,110,None,'black')
                c.create_text(100, 100, fill='black', text="1", font="Verdana 10")
        else: 
            square(90, 90, 110, 110, None, 'black')
        if level >= 2:
            if click_:
                screen = 2
            else:
                square(90,90,110,110,None,'black')
                c.create_text(100, 100, fill='black', text="1", font="Verdana 10")
        else: 
            square(90, 90, 110, 110, 'black', 'black')

    elif screen == 2:

        c.create_text(50,20,fill='black',text=f'fps: {fps}', font='Verdana 15')
        square(x, y, x + Len, y + Wid, None, "#0d00ff")

        for i in range(len(blocktype)):

            square(blockx[i],blocky[i],blockx[i] + blocklen[i],blocky[i] + blockwid[i], blockcol[i][0], blockcol[i][1])

    c.update()




    if screen == 2 :
        try:
            y += 1
            if col('block')[0]:
                    if is_pressed('w') and plhe(col('block')[1]) and not(pllw(col('block')[1])):
                        ymove = -5
                        playsound('games/parcour/jump.mp3')
                    else:
                        if plhe(col('block')[1]) and col('block')[0]:
                            if land == 0 and ymove > 1:
                                playsound('games/parcour/land.mp3')
                                land += 1
                        y -= ymove
                        ymove = 0.1

            else:
                ymove += 0.1
                land = 0
            
            if ymove > 8: ymove = 8

            y += ymove

            y -= 2

            if is_pressed('a'):
                if col('block')[0] and plrt(col('block')[1]) and not(pllf(col('block')[1])):
                    xmove = -(xmove * 1.5)
                    x += -xmove
                    xmove = 0
                else:
                    xmove -= 1
                if xmove < -maxspeed: xmove = -maxspeed
            elif is_pressed('d'):
                if col('block')[0] and pllf(col('block')[1]) and not(plrt(col('block')[1])):
                    xmove = -(xmove * 1.5)
                    x += xmove
                    xmove = 0
                else:
                    xmove += 1
            if xmove > maxspeed: xmove = maxspeed
            else:
                if col('block')[0]:
                    xmove = -(xmove * 1.5)
                    x += xmove
                    xmove = 0
            xmove *= 0.9
            if abs(xmove) < 0.1: xmove = 0
            y += 1

            x += xmove

        except:
            pass

    clock.tick(70)

    click_ = False 
    fps = round(1 / (time() - Time_))
    mouse_update()

    if GetKeyState(0x01) < 0:
        click_ = True
    else:
        click_ = False



windows.mainloop()

