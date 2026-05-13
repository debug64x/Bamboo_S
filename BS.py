import turtle as xr
import time
import random
import simpleaudio as sa
import numpy as np
from astral import moon
from datetime import date

def playaudio(name):
    wave_obj = sa.WaveObject.from_wave_file(name)
    play_obj = wave_obj.play()
    play_obj.wait_done()

def beepaudio(freq=440, duration=0.5, rate=44100):
    t = np.linspace(0, duration, int(rate * duration), False)
    tone = np.sin(2 * np.pi * freq * t)
    audio = (tone * 32767).astype(np.int16)

    play = sa.play_buffer(audio, 1, 2, rate)
    play.wait_done()

screen = xr.Screen()
render = xr.Turtle()
cursor = xr.Turtle()
canvas = screen.getcanvas()

screen.bgcolor("black")
screen.setup(width=600, height=400)
screen.title("Bamboo. S. ICSys")
screen.tracer(0)

render.fillcolor("blue")
render.pencolor("white")
render.shape("square")
render.hideturtle()

cursor.fillcolor("blue")
cursor.penup()
cursor.pencolor("white")
cursor.speed(0)
cursor.left(115)


# booting sequence

render.fillcolor("blue")
render.pencolor("white")
render.penup()
render.goto(0, 0)
render.pendown()

for i in range(6):
    render.write("loading.  ", align="center", font=("Cascadia Mono", 8, "normal"))
    screen.update()
    time.sleep(0.123)
    render.clear()
    render.write("loading.. ", align="center", font=("Cascadia Mono", 8, "normal"))
    screen.update()
    time.sleep(0.123)
    render.clear()
    render.write("loading...", align="center", font=("Cascadia Mono", 8, "normal"))
    screen.update()
    time.sleep(0.123)
    render.clear()

render.begin_fill()
render.forward(100)
render.left(90)
render.forward(100)
render.left(90)
render.forward(200)
render.left(90)
render.forward(100)
render.left(90)
render.forward(200)
render.end_fill()

render.penup()
render.goto(0, 50-12)
render.pendown()
render.write("Bamboo. S.", align="center", font=("Cascadia Mono", 8, "normal"))
screen.update()

time.sleep(0.245)

render.penup()
render.goto(-96, 0)
render.pendown()
render.write("Copyright © BSPL License Bamboo. S.™ 2026.\nAll rights reserved.", align="left", font=("Cascadia Mono", 5, "normal"))
screen.update()

time.sleep(1.245)

render.penup()
render.goto(-100+2, 100-(8*1))
render.pendown()
render.write("Read the BSPL License for more information", align="left", font=("Cascadia Mono", 6, "normal"))
screen.update()

time.sleep(0.245)

render.penup()
render.goto(-100+2, 100-(8*2))
render.pendown()
render.write(random.choice(("Just a second...", "Still Loading...", "See?", "Welcoming", "Sir, am i in Finnland?")), align="left", font=("Cascadia Mono", 6, "normal"))
screen.update()

time.sleep(0.245)

render.penup()
render.goto(-100+2, 100-(8*3))
render.pendown()
render.write("Ready?   A", align="left", font=("Cascadia Mono", 6, "normal"))
screen.update()

time.sleep(0.245)

saytosleep = (
"Hha", "x", "Makes me Wonder", "Wonderland", "Drawing Coconut for 2 Hours", "Coconut",
"DEASD", "Respect", "Source", "4Chan", "mama",
"papa", "Coco", "SFX", "Bamboo", "Apple Coconut Bamboo Soup",
"Lithium", "Neon & South", "Perpedium", "Petrolium", "Perpedium vs Petrolium",
"Neon & South West Coast", "Half-Life 2", "ILOVECANDY", "Jesus Christ", "Lorem Ipsum",
"Do i love you?", "people were here","Yahoo!","i see you"," a no yu si mi",
"Cake Is a Lie","Pickup that Can","The Factory Must grow","Terminator","Cathode",
"Hole","Horse","Doggy","Cat","cat /dev/usr/urandom","OREO!","TomSka was not here","very very interesting", "where is my blood?"
)


render.penup()
render.goto(-100+2, 100-(8*4))
render.pendown()
render.write(random.choice(saytosleep), align="left", font=("Cascadia Mono", 6, "normal"))
screen.update()

time.sleep(1.23)

render.clear()

screen.bgpic("background/explorer.gif")

canvas.focus_set()

def on_move(event):
    try:
        x = canvas.canvasx(event.x)
        y = -canvas.canvasy(event.y)
        cursor.goto(x, y)
        screen.update()
    except Exception:
        pass

bgmenu_open = False
bg = 0
bgs = [
    {"num":0, "name":"sky"}, # These photos are licensed read the license please in 3.6 (the 3 license files are same but different formats)
    {"num":1, "name":"explorer"},
    {"num":2, "name":"parking"},
    {"num":3, "name":"gone"},
    {"num":4, "name":"list"},
    {"num":5, "name":"tired"},
    {"num":6, "name":"restricted"},
    {"num":7, "name":"construction"},
    {"num":8, "name":"familliar"},
    {"num":9, "name":"industrial"},
    {"num":10, "name":"cages"},
    {"num":11, "name":"caution"},
    {"num":12, "name":"long"},
    {"num":13, "name":"graffiti"},
    {"num":14, "name":"known"},
    {"num":15, "name":"far"},
    {"num":16, "name":"complex"},
    {"num":17, "name":"race"},
    {"num":18, "name":"wonderland"},
    {"num":19, "name":"bridge"},
    {"num":20, "name":"clouds"},
    {"num":21, "name":"meadows"},
    {"num":22, "name":"cloudy"},
    {"num":23, "name":"way"},
    {"num":24, "name":"confusion"},
    {"num":25, "name":"inner"},
    {"num":26, "name":"creative"},
    {"num":27, "name":"book"}
]

def bgmenu(event=None):
    global bgmenu_open
    if bgmenu_open:
        render.clear()
        bgmenu_open = False
        return
    
    render.fillcolor("black")
    render.pencolor("white")

    render.penup()
    render.goto(0, 0)
    render.pendown()

    render.begin_fill()

    render.forward(100)
    render.left(90)
    render.forward(100)
    render.left(90)
    render.forward(200)
    render.left(90)
    render.forward(100)
    render.left(90)
    render.forward(200)

    render.end_fill()

    render.penup()
    render.goto(0, 50+17)
    render.pendown()

    render.write("Background Menu", align="center", font=("Cascadia Mono", 8, "normal"))
    render.penup()
    render.goto(0, 50-(0+(8*1)))
    render.pendown()
    render.write(str(bgs[bg]["name"]), align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*2)))
    render.pendown()
    render.write("[J] : Previous Background", align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*3)))
    render.pendown()
    render.write("[K] :   Next   Background", align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*4.25)))
    render.pendown()

    screen.update()
    bgmenu_open = True

    # screen.bgpic("background/explorer.gif")

def pcbg():
    global bg
    if bg > 27:
        bg = 0
    if bg < 0:
        bg = 27
    screen.bgpic("background/" + str(bgs[bg]["name"]) + ".gif")

def nxbg():
    global bg, bgmenu_open
    if not bgmenu_open:
        return
    bg += 1
    pcbg()
    bgmenu_open = False
    bgmenu()

def pvbg():
    global bg, bgmenu_open
    if not bgmenu_open:
        return
    bg -= 1
    pcbg()
    bgmenu_open = False
    bgmenu()

curmenu_open = False
cs = 0
css = [
    {"num":0, "fill":"white", "pen":"black", "name":"default"},
    {"num":1, "fill":"blue",  "pen":"white", "name":"explorer"},
    {"num":2, "fill":"yellow", "pen":"white", "name":"solar"},
    {"num":3, "fill":"yellow", "pen":"black", "name":"solar shield"},
    {"num":4, "fill":"lime", "pen":"white", "name":"wind breaker"},
    {"num":5, "fill":"lime", "pen":"black", "name":"wind breaker dark"},
    {"num":6, "fill":"grey", "pen":"white", "name":"super default"},
    {"num":7, "fill":"black", "pen":"white", "name":"hyper default"},
    {"num":8, "fill":"grey", "pen":"grey", "name":"super sence default"},
    {"num":9, "fill":"black", "pen":"black", "name":"hyper black default"},
    {"num":10, "fill":"", "pen":"white", "name":"liquid transperent white"},
    {"num":11, "fill":"", "pen":"blue", "name":"liquid transperent water"},
    {"num":12, "fill":"", "pen":"green", "name":"liquid transperent toxic"},
    {"num":13, "fill":"white", "pen":"", "name":"mini-wubis white"},
    {"num":14, "fill":"black", "pen":"", "name":"mini-wubis dark"},
    {"num":15, "fill":"yellow", "pen":"", "name":"mini-wubis winner"},
    {"num":15, "fill":"green", "pen":"", "name":"mini-wubis toxic"},
]

def csmenu(event=None):
    global curmenu_open
    if curmenu_open:
        render.clear()
        curmenu_open = False
        return
    
    render.fillcolor("black")
    render.pencolor("white")

    render.penup()
    render.goto(0, 0)
    render.pendown()

    render.begin_fill()

    render.forward(100)
    render.left(90)
    render.forward(100)
    render.left(90)
    render.forward(200)
    render.left(90)
    render.forward(100)
    render.left(90)
    render.forward(200)

    render.end_fill()

    render.penup()
    render.goto(0, 50+17)
    render.pendown()

    render.write("Cursor Menu", align="center", font=("Cascadia Mono", 8, "normal"))
    render.penup()
    render.goto(0, 50-(0+(8*1)))
    render.pendown()
    render.write(str(css[cs]["name"]), align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*2)))
    render.pendown()
    render.write("[J] : Previous Cursor", align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*3)))
    render.pendown()
    render.write("[K] :   Next   Cursor", align="center", font=("Cascadia Mono", 6, "normal"))
    render.penup()
    render.goto(0, 50-(17+(8*4.25)))
    render.pendown()

    screen.update()
    curmenu_open = True

    # screen.bgpic("background/explorer.gif")

def pccs():
    global cs
    if cs > 15:
        cs = 0
    if cs < 0:
        cs = 15
    cursor.fillcolor(str(css[cs]["fill"]))
    cursor.pencolor(str(css[cs]["pen"]))

def nxcs():
    global cs, curmenu_open
    if not curmenu_open:
        return
    cs += 1
    pccs()
    curmenu_open = False
    csmenu()

def pvcs():
    global cs, curmenu_open
    if not curmenu_open:
        return
    cs -= 1
    pccs()
    curmenu_open = False
    csmenu()

canvas.focus_set()
canvas.bind("<Motion>", on_move)

canvas.bind("<Enter>", lambda e: canvas.config(cursor="none"))
canvas.bind("<Leave>", lambda e: canvas.config(cursor=""))

def prev():
    if bgmenu_open:
        pvbg()
    elif curmenu_open:
        pvcs()

def next():
    if bgmenu_open:
        nxbg()
    elif curmenu_open:
        nxcs()

# workfork

render.penup()
render.goto(-300, -200)
render.pendown()
render.left(180)
render.pencolor("white")
render.fillcolor("black")
render.begin_fill()
render.forward(-13)
render.left(-90)
render.forward(600)
render.left(-90)
render.forward(-13)
render.end_fill()

render.penup()
render.goto(-300, -200)
render.right(-90)
render.right(-90)
render.right(180)
render.pendown()
render.pencolor("white")
render.fillcolor("black")
render.begin_fill()
render.forward(600)
render.left(-90)
render.forward(-14+-6)
render.left(-90)
render.forward(600)
render.left(-90)
render.forward(-14+-6)
render.end_fill()

phase = moon.phase(date.today())
print(f"Phase value: {phase:.1f}")  # 0=new, 7=first quarter, 14=full, 21=last quarter

screen.onkeypress(bgmenu, "q")
screen.onkeypress(csmenu, "x")
screen.onkeypress(prev, "j")
screen.onkeypress(next, "k")
screen.listen()

screen.mainloop()