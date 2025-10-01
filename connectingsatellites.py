import pgzrun,random,pyautogui,time
WIDTH,HEIGHT = pyautogui.size()
satellite = []
starttime = time.time()
gamestate = "start"
r = random.randint(5,8)
for i in range(r):
    s = Actor("sat.png")
    s.pos = random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
    satellite.append(s)
nextsatellite = 0   
lines = []    
totaltime = 0
def draw():
    screen.blit("space.png",(0,0))
    if gamestate == "start":
        screen.draw.text("Click on the screen to start the game \n Connect all the satellites by clicking on them in a correct order",(WIDTH/3,HEIGHT/3))
    
    for i,s in enumerate(satellite):
        s.draw()
        screen.draw.text(str(i+1),(s.pos[0]-30,s.pos[1]-30))
    for i in lines:
        screen.draw.line(i[0],i[1],"white")
    if nextsatellite < r :
        screen.draw.text("time taken" + str(totaltime),(50,50)) 
    else:
        screen.draw.text("time taken" + str(totaltime),(50,50))          
  
def update():
    global totaltime
    if nextsatellite < r and gamestate == "play":
        totaltime = time.time() - starttime
        totaltime = round(totaltime,2)
        print(totaltime)


def on_mouse_down(pos):
    global nextsatellite,lines,gamestate
    if gamestate == "start":
        gamestate = "play"
    if nextsatellite < r and gamestate == "play" :
        if satellite[nextsatellite].collidepoint(pos):
            if nextsatellite :
                lines.append((satellite[nextsatellite-1].pos,satellite[nextsatellite].pos))
                nextsatellite += 1
            else:
                nextsatellite += 1    
        else:
            lines = []
            nextsatellite = 0 


pgzrun.go()