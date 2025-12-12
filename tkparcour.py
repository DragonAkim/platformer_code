'''
 # INTROUDCTION #

hi everyone, to play this game, you have to install some 
libraries, so that it works.

 # HOW TO INSTALL #

if you just started or don't know how to program in python, 
then this might be important for you in programming.

professionals, skip this paragraph, you might know this.

So, to install a library, you have to go to the terminal, 
where the output is printed, and you need to type 
'pip install {library}'. it might take time (or not work 
if you have a mac), but when you finish you will be able
to write in the terminal again.

 # LIBRARIES #

before you play, you need to install these libraries:

- pygame
- win32api
- keyboard

will be updating clicks using pygame
'''
from tkinter import *
from tkinter.ttk import *
# from keyboard import *
from time import *
from math import *
from win32api import *
import timepro as t
import pygame as p
from filepro import *
from copy import *

t.edit.settimer()

mousex = 0
mousey = 0
click_ = False

windows = Tk()
windows.title('parcour')
windows.geometry('0x0')

c = Canvas(windows, width=1350, height=690)
c.pack(anchor='w')

p.mixer.init()
p.init()

clock = p.time.Clock()

levels = {
    '1':[[100, 300, 300, 500, 700], [250, 300, 275, 260, 220], [150, 150, 25, 150, 150], [50, 50, 25, 50, 50], ['block', 'block', 'danger', 'block', 'end'], ['block1', 'block2', 'danger1', 'block3', 'End'], [['gray', 'black'], ['gray', 'black'], ['#ba0000', '#ff0000'], ['gray', 'black'], ['#06c300', '#09ff00']], [200, 200], [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0]], 'level 1: the beginning'],
    '3':[[100, 801, 665, 597, 900, 1100, 298, 1032], [250, 267, 328, 198, 350, 400, 158, 156], [150, 100, 200, 50, 50, 150, 200, 100], [50, 100, 50, 150, 50, 50, 50, 100], ['block', 'danger', 'water', 'ladder', 'enemy', 'moveblock', 'block', 'end'], ['block2', 'danger1', 'water1', 'ladder1', 'enemy1', 'moveblock1', 'block1', 'end1'], [['Turquoise', '#30EDCD'], ['red', '#F60909'], ['blue', '#516EB8'], ['yellow', '#CFC919'], ['red', '#D60909'], ['grey', '#808080'], ['black', '#000000'], ['green', '#00ff44']], [200, 200], [[0, 0], [0, 0], [0, 0], [0, 0], [0.5, 0], [-5, 0], [0, 0], [0, 0]], 'level test'],
    '2':[[0, 500, 900, 200, 600, 400, 750, 550, 900, 700, 1050, 400, 800, 1100, 220, 420, 760, 560, 910, 1200], [650, 650, 650, 550, 550, 450, 450, 350, 350, 250, 250, 630, 630, 630, 550, 450, 450, 350, 350, 200], [400, 300, 450, 150, 120, 100, 150, 80, 120, 100, 150, 100, 100, 100, 20, 20, 20, 20, 20, 50], [40, 40, 40, 30, 30, 30, 30, 30, 30, 30, 30, 20, 20, 20, 100, 100, 100, 100, 100, 50], ['block', 'block', 'block', 'block', 'block', 'block', 'block', 'block', 'block', 'block', 'block', 'danger', 'danger', 'danger', 'ladder', 'ladder', 'ladder', 'ladder', 'ladder', 'end'], ['ground1', 'ground2', 'ground3', 'platform1', 'platform2', 'platform3', 'platform4', 'platform5', 'platform6', 'platform7', 'platform8', 'spike1', 'spike2', 'spike3', 'ladder1', 'ladder2', 'ladder3', 'ladder4', 'ladder5', 'endpoint'], [[None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], [None, '#000000'], ['green', '#000000']], [50, 500], [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]], 'level 2: My god damn homework']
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
blockmove = []
playerspawn = [None, None]
lvname = 'Untitled level'
maxspeed = 3
col_ = True
screen = 0
level = 1
sellevel = None

def line(x1, y1, x2, y2, Fill):
    if Fill == '':
        c.create_line(x1, y1, x2, y2, fill='#000000')
    else:
        c.create_line(x1, y1, x2, y2, fill=f'{Fill}')

def download(List):
    global blockx, blocky, blocklen, blockwid, blocktype, blockname, blockcol, playerspawn, blockmove, lvname, x, y
    blockx = List[0].copy()
    blocky = List[1].copy()
    blocklen = List[2].copy()
    blockwid = List[3].copy()
    blocktype = List[4].copy()
    blockname = List[5].copy()
    blockcol = List[6].copy()
    playerspawn = List[7].copy()
    blockmove = List[8].copy()
    lvname = List[9]
    x, y = playerspawn[0], playerspawn[1]
    t.edit.resettimer()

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
    if y >= blocky[index] + blockwid[index]:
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
    if y + Wid - 1 <= blocky[index]:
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


titlesize = 0
land = 0
dead = 0
Key = []

def pressed(key=str()):
    for i in range(len(Key)):
        if Key[i] == key:
            return True
    return False

def loop():
    global Time_, screen, titlesize, c, windows, click_, mousex, mousey, level, sellevel, levels, blockx, blockcol, blocklen, blockmove,blockname,blocktype,blockwid,blocky,x,y,Len,Wid,land,result, xmove, ymove,playerspawn,clock,fps

    clock.tick(70)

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
                sellevel = 1
                download(levels[str(sellevel)])
                screen = 2
            else:
                square(90,90,110,110,Fill=None,out='black')
                c.create_text(100, 100, fill='black', text="1", font="Verdana 10")
        else: 
            square(90, 90, 110, 110, None, 'black')
            pass
        if level >= 2:
            if click_ and collision(mousex,mousey,120,90,140,110,0,0):
                sellevel = 2
                download(levels[str(sellevel)])
                screen = 2
            else:
                square(120,90,140,110,None,'black')
                c.create_text(130, 100, fill='black', text="2", font="Verdana 10")
                pass
        else: 
            square(120, 90, 140, 110, 'grey', 'black')
            c.create_text(130, 100, fill='black', text="2", font="Verdana 10")
            pass






    elif screen == 2:

        c.create_text(50,20,fill='black',text=f'fps: {fps}', font='Verdana 15', anchor='w') 
        c.create_text(675, 20, fill='black', text=lvname, font='Verdana 15')      

        for i in range(len(blocktype)):
            if blocktype[i] == 'moveblock' or blocktype[i] == 'enemy':
                blockx[i] += cos(t.get.timer()) * blockmove[i][0]
                blocky[i] += cos(t.get.timer()) * blockmove[i][1]
            square(blockx[i],blocky[i],blockx[i] + blocklen[i],blocky[i] + blockwid[i], blockcol[i][0], blockcol[i][1])

        square(x, y, x + Len, y + Wid, None, "#0d00ff")




    elif screen == 3:

        c.create_text(675, 100, fill='green', text=f'level {sellevel} complete!', font='Verdana 30')
        if sellevel == level:
            level += 1
        if collision(mousex,mousey,625,200,725,250,0,0):
            if click_:
                level += 1
                sellevel += 1
                download(levels[str(sellevel)])
                screen = 2
            else:
                square(625,200,725,250,"green",'black')
                c.create_text(675, 225, fill='black', text=f"level {sellevel + 1}", font="Verdana 10")
        else:
            square(625,200,725,250,None,'black')
            c.create_text(675, 225, fill='black', text=f"level {sellevel + 1}", font="Verdana 10")
            pass
        
        

    c.update()





    if screen == 2:
        try:
            if col('moveblock')[0]:
                y -= 1
                result = col('moveblock')
            else:
                result = col('block')
            y += 1
            if result[0]:
                    y -= 1
                    if pressed('w') and (plhe(result[1])):
                        y -= 2
                        ymove = -5
                        playsound('Python/games/parcour/jump.mp3')
                    else:
                        y += 1
                        if plhe(result[1]):
                            if land == 0 and ymove > 0.1:
                                playsound('Python/games/parcour/land.mp3')
                                land += 1
                        y -= ymove
                        ymove = 0.1

            else:
                if pressed('w') and col('water')[0]:
                    ymove = -1
                elif col('water')[0]:
                    ymove = 0.5
                elif pressed('w') and col('ladder')[0]:
                    ymove = -2
                elif pressed('s') and col('ladder')[0]:
                    ymove = 2
                elif col('ladder')[0]:
                    ymove = 0
                else:
                    ymove += 0.1
                land = 0
            
            if ymove > 8: ymove = 8

            y -= 1

            y += ymove

            y -= 1

            

            if pressed('a'):
                result = col('block')
                if result[0]:
                    xmove = -(xmove * 2)
                    x += xmove
                    xmove = 0
                else:
                    xmove -= 1
                    if xmove < -maxspeed: xmove = -maxspeed
            else:
                result = col('block')
                if result[0]:
                    xmove = -(xmove * 1.5)
                    x += xmove
                    xmove = 0



            if pressed('d'):
                result = col('block')
                if result[0]:
                    xmove = -(xmove * 2)
                    x += xmove
                    xmove = 0
                else:
                    xmove += 1
                    if xmove > maxspeed: xmove = maxspeed
            else:
                result = col('block')
                if result[0]:
                    xmove = -(xmove * 1.5)
                    x += xmove
                    xmove = 0


            xmove *= 0.9
            if abs(xmove) < 0.1: xmove = 0
            y += 1

            x += xmove

            if col('danger')[0]:
                download(levels[str(sellevel)])
                print(levels[str(sellevel)])
                x = playerspawn[0]
                y = playerspawn[1]
                xmove = 0
                ymove = 0
                playsound('Python/games/parcour/die.wav')
            
            if col('end')[0]: screen = 3
        except:
            pass

    fps = round(1 / (time() - Time_))
    mouse_update()

    windows.after(1, loop)

loop()

def check(e):
    global Key
    if e.char not in Key:
        Key.append(e.char)
    print(Key)

def release(e):
    global Key
    for i in range(len(Key)):
        if Key[i] == e.char:
            Key.pop(i)
            break
    print(Key)

windows.bind('<KeyPress>', check)
windows.bind('<KeyRelease>', release)
    

def on_click(event):
    global click_
    click_ = True
    print(click_)
def on_release(event):
    global click_
    click_ = False
    print(click_)
c.bind('<Button>', on_click)
c.bind('<ButtonRelease>', on_release)


windows.mainloop()

