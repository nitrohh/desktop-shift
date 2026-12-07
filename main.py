
#import tkinter as tkinter
from desktopImages import *     #Imports Tkinter, PIL image & image TK, and deskTop image function.
#from PIL import Image, ImageTk
from queue import Queue, Empty
from pynput.mouse import Listener
import random
from playsound3 import playsound


root_is_focused = False
doorstateleft = 0   #0 for open, 1 for closed, 2 for dangerous, 3 for jammed.
lightstateleft = 0  #1 for on, 0 for off
doorstateright = 0
lightstateright = 0
BackOrForth = [i for i in range (1, 3)]
opportunityValues = [i for i in range (1, 21)]
jumpscare = 0
power = 20
totalDooruse = 0
punishment = 0
menu = 1
gamestart = 0
sounds = 1
initialKindness = 0
initialTimer = 0
kindness = initialKindness
nodoorlights = 0
infinitepower = 0
timer = initialTimer

def gametimer():
    global doorstateleft
    global doorstateright

    if gamestart == 1 and initialTimer > 0:
        doorstateleft = 1
        doorstateright = 1
        image = Image.open("sixintheAM.png")
        resized_image = image.resize((displayWidth, displayHeight))
        img.image = ImageTk.PhotoImage(resized_image)
        label.config(image=img.image, bg="grey")
        root.state('zoomed')
        if sounds == 1:
            playsound("FNAF - 6 AM sound.mp3", block=False)
        root.after(10000, root.destroy)
def cheat_check():
    global punishment
    global totalDooruse
    global power
    global doorstateleft
    global doorstateright
    if infinitepower == 1:
        return
    if punishment == 1:
        image = Image.open("Power got you.png")
        resized_image = image.resize((displayWidth, displayHeight))
        img.image = ImageTk.PhotoImage(resized_image)
        label.config(image=img.image, bg="grey")
        root.state('zoomed')
        if sounds == 1:
            playsound("deathsfx.mp3", block = False)
        root.after(4000, root.destroy)
        return
    if power < 0:
        punishment = 1
    if totalDooruse == 0 and doorstateleft != 0:
        punishment = 1
    if totalDooruse == 0 and doorstateright != 0:
        punishment = 1
    totalDooruse = 0
    power = 20
    if punishment == 1:
        if sounds == 1:
            playsound("PowerOutage.mp3", block=False)
        door1.image = tkinter.PhotoImage(file="doorrightopen.png")  # close the door while the lights are off
        label1.config(image=door1.image, bg="grey")
        button1.image = tkinter.PhotoImage(file="door0light0right.png")
        label3.config(image=button1.image, bg="grey")
        doorstateright = 1
        door2.image = tkinter.PhotoImage(file="doorleftopen.png")
        label2.config(image=door2.image, bg="grey")
        button2.image = tkinter.PhotoImage(file="door0light0.png")
        label4.config(image=button2.image, bg="grey")
        doorstateleft = 1
    root.after(60000, cheat_check)


def movement_tickB():
    movement_opportunityB(Bunny)
    if jumpscare == 1:
        image = Image.open("Bonnie got you.png")
        resized_image = image.resize((displayWidth, displayHeight))
        img.image = ImageTk.PhotoImage(resized_image)
        label.config(image=img.image, bg="grey")
        root.state('zoomed')
        if sounds == 1:
            playsound("deathsfx.mp3", block = False)
        root.after(4000, root.destroy)
        return

    movement_after_idB[0] = root.after(4970, movement_tickB)
    
def movement_tickC():
    movement_opportunityC(Chicken)
    if jumpscare == 2:
        image = Image.open("Chica got you.png")
        resized_image = image.resize((displayWidth, displayHeight))
        img.image = ImageTk.PhotoImage(resized_image)
        label.config(image=img.image, bg="grey")
        root.state('zoomed')
        if sounds == 1:
            playsound("deathsfx.mp3", block = False)
        root.after(4000, root.destroy)
        return

    movement_after_idC[0] = root.after(4980, movement_tickC)

def mouse_tick():
    process_mouse_events()
    mouse_after_id[0] = root.after(200, mouse_tick)

def movement_opportunityB(animatronic):
    global jumpscare
    global kindness
    #print(f"{animatronic}")
    rollB = random.choice(opportunityValues)
    if rollB <= animatronic[1] and gamestart == 1:
        if animatronic[0] == 7:
            rollBB = random.choice(BackOrForth)
            if rollBB > 1:
                jumpscare = 1
                return 0

        if animatronic[0] == 6 and doorstateleft == 1:
            animatronic[0] = 1
            kindness = initialKindness
            return 0

        if animatronic[0] == 6 and doorstateleft == 0:     #gameover buddy
            if kindness > 0:
                kindness -= 1
                return 0
            if sounds == 1:
                playsound("FNAF 3 OST - Bonnie's Lullaby.mp3", block=False)
            animatronic[0] = 7
            return 0

        if animatronic[0] == 5:                     #If he is in the corner, he can move to the door or back into the supply closet.
            rollBB = random.choice(BackOrForth)
            if rollBB > 1:
                animatronic[0] += 1
                return 0
            else:
                animatronic[0] -= 1
                return 0

        if animatronic[0] == 4:                     #If he is in the supply closet, he can either move to the door or back into the hallway
            rollBB = random.choice(BackOrForth)
            if rollBB > 1:
                animatronic[0] += 2
                return 0
            else:
                animatronic[0] -= 1
                return 0

        if animatronic[0] == 3:
            rollBB = random.choice(BackOrForth)   #Bonnie remains in the left hall once he has made it
            if rollBB > 1:
                animatronic[0] = 4
                return 0
            else:
                animatronic[0] = 5
                return 0

        if animatronic[0] == 2:
            rollBB = random.choice(BackOrForth)  # Bonnie moves either back to diner or into the hallway
            if rollBB > 1:
                animatronic[0] = 1
                return 0
            else:
                animatronic[0] = 3
                return 0

        if animatronic[0] == 0 or animatronic[0] == 1:  #Stops Bonnie from going back to showstage or into the negatives
            animatronic[0] += 1
            return 0    #stop the function

def movement_opportunityC(animatronic):
    global jumpscare
    global kindness
    #print(f"{animatronic}")
    rollC = random.choice(opportunityValues)
    if rollC <= animatronic[1] and gamestart == 1:
        if animatronic[0] == 0:  #Stops Bonnie from going back to showstage or into the negatives
            animatronic[0] += 1
            return 0    #stop the function
        if animatronic[0] == 1:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                animatronic[0] = 2
            else:
                animatronic[0] = 3
            return 0
        if animatronic[0] == 2:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                animatronic[0] = 4
            else:
                animatronic[0] = 3
            return 0
        if animatronic[0] == 3:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                animatronic[0] = 2
            else:
                animatronic[0] = 4
            return 0
        if animatronic[0] == 4:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                animatronic[0] = 1
            else:
                animatronic[0] = 5
            return 0
        if animatronic[0] == 5:
            animatronic[0] = 6
            return 0
        if animatronic[0] == 6:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                animatronic[0] = 5
            else:
                animatronic[0] = 7
            return 0

        if animatronic[0] == 7 and doorstateright == 1:
            animatronic[0] = 4
            kindness = initialKindness
            return 0

        if animatronic[0] == 7 and doorstateright == 0:     #gameover buddy
            if kindness > 0:
                kindness -= 1
                return 0
            if sounds == 1:
                playsound("Five Nights at Freddy's 3 Soundtrack - Chica's Party.mp3", block=False)
            animatronic[0] = 8
            return 0

        if animatronic[0] == 8:
            rollCC = random.choice(BackOrForth)
            if rollCC > 1:
                jumpscare = 2
            return 0

# Enemies and their positions on the cameras, difficulty level.
Bear = [0, 0] #6 paths 0=1A, 1=1B, 2=7, 3=6, 4=4A, 5=4B, 6=Jumpscare
Bunny = [0, 20] #7 paths 0=1A, 1=1B, 2=5, 3=2A, 4=3, 5=2B, 6=LDoor, 7=Jumpscare
Chicken = [0, 20] #8 PATHS 0=1A, 1=1B, 2=7, 3=6, 4=4A, 5=4A, 6=4B, 7=RDoor, 8=Jumpscare
Fox = [0, 0]





def close_app():
    listener.stop()
    root.destroy()
mouse_events = Queue()

def check_root_focus():         #This function changes values depending on whether the tab is focused or not
    global root_is_focused

    widget = root.focus_get()
    focused = widget is not None and widget.winfo_toplevel() == root
    #print(focused)
    if focused != root_is_focused:
        root_is_focused = focused
    #    print("I have gained the focus")
        camera = 0
    else:
    #    print("I have lost the focus")
        camera = 1
    root_is_focused = False
    return camera


def on_click(x, y, button, pressed):
    if pressed:  # Only report the press, not the release
        mouse_events.put((x, y, button))

listener = Listener(on_click=on_click)
listener.start()

#MOUSE INPUT STUFF ABOVE

def on_focus_change(event):
    root.after_idle(check_root_focus)

def get_display_sizeW():    #Gets the width of the monitor to have an accurate idea of the resolution
    root = tkinter.Tk()     #Getwidth = root.winfo_screenwidth()
    root.update_idletasks()
    root.attributes('-fullscreen', True)
    root.state('iconic')
    width = root.winfo_screenwidth()
    root.destroy()
    return width

def get_display_sizeH():    #Gets the height of the monitor to have an accurate idea of the resolution
    root = tkinter.Tk()
    root.update_idletasks()
    root.attributes('-fullscreen', True)
    root.state('iconic')
    height = root.winfo_screenheight()
    root.destroy()
    return height

displayHeight = get_display_sizeH()
displayWidth = get_display_sizeW()
#R = right, L = left, W = width, H = height... D = door, B = button.
displayAdjustmentBRW = displayWidth - 70 #Properly places screen props based on screen's resolution
displayAdjustmentBRH = displayHeight - 475
displayAdjustmentBLW = -10
displayAdjustmentBLH = displayHeight - 475
displayAdjustmentDRW = displayWidth - 220
displayAdjustmentDRH = displayHeight - 550
displayAdjustmentDLW = 0 + 64
displayAdjustmentDLH = displayHeight - 550

root = tkinter.Tk()

    #print(f"{displayWidth} and {displayHeight}")
root.wm_attributes("-topmost", True)
root.title("Cameras")
root.geometry(f"{displayWidth}x{displayHeight}")
image = Image.open("CAM1A3_FBC.png")
resized_image = image.resize((displayWidth, displayHeight))

img = ImageTk.PhotoImage(resized_image)
label = tkinter.Label(image=img)
label.image = img  # Keep a reference to avoid garbage collection
outputText = 'Click on an interactable to see its current state'
var = StringVar()
var.set(outputText)
textmenu = Label(root, textvariable=var, anchor=NW, justify=LEFT, wraplength=398)
textmenu.pack()

#DOOR 1------------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------
door1 = tkinter.Toplevel()
# The image must be stored to Tk or it will be garbage collected.
door1.image = tkinter.PhotoImage(file='doorrightopen.png')             #Set the image of root to door png
label1 = tkinter.Label(door1, image=door1.image, bg='grey')    #Make a label to hold visual media, in this case, the properties of the door png
desktopImage(door1, displayAdjustmentDRW, displayAdjustmentDRH)
#DOOR 2------------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------
door2 = tkinter.Toplevel()
door2.image = tkinter.PhotoImage(file='doorleftopen.png')             #Set the image of root to door png
label2 = tkinter.Label(door2, image=door2.image, bg='grey')    #Make a label to hold visual media, in this case, the properties of the door png
desktopImage(door2, displayAdjustmentDLW, displayAdjustmentDLH)
#BUTTON1-----------------------------------------------------------------------------------------------------------------
button1 = tkinter.Toplevel()
button1.image = tkinter.PhotoImage(file='door0light0right.png')             #Set the image of root to door png
label3 = tkinter.Label(button1, image=button1.image, bg='grey')    #Make a label to hold visual media, in this case, the properties of the door png
desktopImage(button1, displayAdjustmentBRW, displayAdjustmentBRH)

#BUTTON2-----------------------------------------------------------------------------------------------------------------
button2 = tkinter.Toplevel()
button2.image = tkinter.PhotoImage(file='door0light0.png')             #Set the image of root to door png
label4 = tkinter.Label(button2, image=button2.image, bg='grey')    #Make a label to hold visual media, in this case, the properties of the door png
desktopImage(button2, displayAdjustmentBLW, displayAdjustmentBLH)
#BUTTON2-----------------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------

for window in (root, door1, door2):                     #Binds
        window.bind("<FocusIn>", on_focus_change)
        window.bind("<FocusOut>", on_focus_change)

def process_mouse_events(): #ADD ANIMATRONIC INTERACTIONS LATER
    global doorstateleft    #global necessary so that doorstate does not become local to the function
    global lightstateleft
    global doorstateright
    global lightstateright
    global totalDooruse
    global power
    global sounds
    global menu
    global initialKindness
    global initialTimer
    global nodoorlights
    global infinitepower
    global timer
    global gamestart
    try:
        while True:
            x, y, button = mouse_events.get_nowait()
            #print(f"Mouse clicked at ({x}, {y}) with {button}")#Door and light toggles.
            #print(f"{jumpscare}")
            #print(check_root_focus())
            if punishment == 1:
                if sounds == 1:
                    playsound("FNAF Buttons Won't Work - Gaming Sound Effect (HD).mp3", block=False)
                break

            if (x > 1870 * (displayWidth/1920) and x < 1905 * (displayWidth/1920) and   #Bottom right
                    y < 767 * (displayHeight/1080) and y > 719 * (displayHeight/1080) and check_root_focus() == 1):
                if nodoorlights == 1:
                    if sounds == 1:
                        playsound("FNAF Buttons Won't Work - Gaming Sound Effect (HD).mp3", block=False)
                    break
                if lightstateright == 0 and doorstateright == 0 and Chicken[0] == 7:
                    if sounds == 1:
                        playsound("FNAF 1 animatronic at the door sound effect.mp3", block=False)
                    button1.image = tkinter.PhotoImage(file="door0light1right.png")
                    label3.config(image=button1.image, bg="grey")
                    door1.image = tkinter.PhotoImage(file="doorrightchica.png")
                    label1.config(image=door1.image, bg="grey")
                    lightstateright = 1
                    break

                if lightstateright == 0 and doorstateright == 1:  #Upon click, if the lights are off and the door is closed(turn on lights while door is closed)
                    button1.image = tkinter.PhotoImage(file="door1light1right.png")
                    label3.config(image=button1.image, bg="grey")
                    lightstateright = 1
                    #print(f"{Bunny}")
                    break

                if lightstateright == 1 and doorstateright == 1:     #Upon click if the lights are on and the door is closed(turn off lights)
                    button1.image = tkinter.PhotoImage(file="door1light0right.png")
                    label3.config(image=button1.image, bg="grey")
                    lightstateright = 0
                    break

                if lightstateright == 1:     #Upon click if the lights are on and the door is open(turn off lights)
                    button1.image = tkinter.PhotoImage(file="door0light0right.png")
                    label3.config(image=button1.image, bg="grey")
                    door1.image = tkinter.PhotoImage(file="doorrightopen.png")
                    label1.config(image=door1.image, bg="grey")
                    lightstateright = 0
                    break

                button1.image = tkinter.PhotoImage(file="door0light1right.png")#Turn on the lights while door is open
                label3.config(image=button1.image, bg="grey")
                door1.image = tkinter.PhotoImage(file="doorrightnoone.png")
                label1.config(image=door1.image, bg="grey")
                lightstateright = 1


            if (x > 1870 * (displayWidth/1920) and x < 1905 * (displayWidth/1920) and   #Top right
                    y < 693 * (displayHeight/1080) and y > 640 * (displayHeight/1080) and check_root_focus() == 1):
                totalDooruse += 1
                power -= 1
                if sounds == 1:
                    playsound("FNAF 1 Door Slamming - Sound Effect.mp3", block=False)

                if doorstateright == 1 and lightstateright == 1 and Chicken[0] == 7:
                    door1.image = tkinter.PhotoImage(file="doorrightchica.png")  # close the door while the lights are off
                    label1.config(image=door1.image, bg="grey")
                    button1.image = tkinter.PhotoImage(file="door0light1right.png")
                    label3.config(image=button1.image, bg="grey")
                    doorstateright = 0
                    break

                if doorstateright == 1 and lightstateright == 1:  #Upon clicking if the door is open and the lights are on(open the door but illuminate the hall)
                    door1.image = tkinter.PhotoImage(file="doorrightnoone.png")
                    label1.config(image=door1.image, bg="grey")
                    button1.image = tkinter.PhotoImage(file="door0light1right.png")
                    label3.config(image=button1.image, bg="grey")
                    doorstateright = 0
                    break

                if doorstateright == 1:  #Upon clicking if the door is closed but the lights are off(open the door)
                    door1.image = tkinter.PhotoImage(file="doorrightopen.png")
                    label1.config(image=door1.image, bg="grey")
                    button1.image = tkinter.PhotoImage(file="door0light0right.png")
                    label3.config(image=button1.image, bg="grey")
                    doorstateright = 0
                    break

                if doorstateright == 0 and lightstateright == 1:  #Upon clicking if the door is open but the lights are on(close the door while keeping the lights on)
                    door1.image = tkinter.PhotoImage(file="doorright.png")
                    label1.config(image=door1.image, bg="grey")
                    button1.image = tkinter.PhotoImage(file="door1light1right.png")
                    label3.config(image=button1.image, bg="grey")
                    doorstateright = 1
                    break

                door1.image = tkinter.PhotoImage(file="doorright.png")   #close the door while the lights are off
                label1.config(image=door1.image, bg="grey")
                button1.image = tkinter.PhotoImage(file="door1light0right.png")
                label3.config(image=button1.image, bg="grey")
                doorstateright = 1

            if (x > 17 * (displayWidth/1920) and x < 52 * (displayWidth/1920) and
                    y < 763 * (displayHeight/1080) and y > 714 * (displayHeight/1080) and check_root_focus() == 1): #Bottom left
                if nodoorlights == 1:
                    if sounds == 1:
                        playsound("FNAF Buttons Won't Work - Gaming Sound Effect (HD).mp3", block=False)
                    break
                if lightstateleft == 0 and doorstateleft == 0 and Bunny[0] == 6:
                    if sounds == 1:
                        playsound("FNAF 1 animatronic at the door sound effect.mp3", block=False)
                    button2.image = tkinter.PhotoImage(file="door0light1.png")
                    label4.config(image=button2.image, bg="grey")
                    door2.image = tkinter.PhotoImage(file="doorleftbonnie.png")
                    label2.config(image=door2.image, bg="grey")
                    lightstateleft = 1
                    break

                if lightstateleft == 0 and doorstateleft == 1:
                    button2.image = tkinter.PhotoImage(file="door1light1.png")
                    label4.config(image=button2.image, bg="grey")
                    lightstateleft = 1
                    break

                if lightstateleft == 1 and doorstateleft == 1:
                    button2.image = tkinter.PhotoImage(file="door1light0.png")
                    label4.config(image=button2.image, bg="grey")
                    lightstateleft = 0
                    break

                if lightstateleft == 1:
                    button2.image = tkinter.PhotoImage(file="door0light0.png")
                    label4.config(image=button2.image, bg="grey")
                    door2.image = tkinter.PhotoImage(file="doorleftopen.png")
                    label2.config(image=door2.image, bg="grey")
                    lightstateleft = 0
                    break

                button2.image = tkinter.PhotoImage(file="door0light1.png")
                label4.config(image=button2.image, bg="grey")
                door2.image = tkinter.PhotoImage(file="doorleftnoone.png")
                label2.config(image=door2.image, bg="grey")
                lightstateleft = 1


            if (x > 17 * (displayWidth/1920) and x < 52 * (displayWidth/1920) and
                    y < 686 * (displayHeight/1080) and y > 634 * (displayHeight/1080) and check_root_focus() == 1): #Top left
                totalDooruse += 1
                power -= 1
                if sounds == 1:
                    playsound("FNAF 1 Door Slamming - Sound Effect.mp3", block=False)

                if doorstateleft == 1 and lightstateleft == 1 and Bunny[0] == 6:
                    door2.image = tkinter.PhotoImage(file="doorleftbonnie.png")
                    label2.config(image=door2.image, bg="grey")
                    button2.image = tkinter.PhotoImage(file="door0light1.png")
                    label4.config(image=button2.image, bg="grey")
                    doorstateleft = 0
                    break

                if doorstateleft == 1 and lightstateleft == 1:
                    door2.image = tkinter.PhotoImage(file="doorleftnoone.png")
                    label2.config(image=door2.image, bg="grey")
                    button2.image = tkinter.PhotoImage(file="door0light1.png")
                    label4.config(image=button2.image, bg="grey")
                    doorstateleft = 0
                    break

                if doorstateleft == 1:
                    door2.image = tkinter.PhotoImage(file="doorleftopen.png")
                    label2.config(image=door2.image, bg="grey")
                    button2.image = tkinter.PhotoImage(file="door0light0.png")
                    label4.config(image=button2.image, bg="grey")
                    doorstateleft = 0
                    break

                if doorstateleft == 0 and lightstateleft == 1:
                    door2.image = tkinter.PhotoImage(file="doorleft.png")
                    label2.config(image=door2.image, bg="grey")
                    button2.image = tkinter.PhotoImage(file="door1light1.png")
                    label4.config(image=button2.image, bg="grey")
                    doorstateleft = 1
                    break

                door2.image = tkinter.PhotoImage(file="doorleft.png")
                label2.config(image=door2.image, bg="grey")
                button2.image = tkinter.PhotoImage(file="door1light0.png")
                label4.config(image=button2.image, bg="grey")
                doorstateleft = 1
#-------------------------------------------------------------------------------------------------------------
#----------------------------- `CAMERAS ----------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------------------

            if check_root_focus() == 0:
                if menu != 0:
                    if menu == 1:
                        image = Image.open("desktopshiftMenu.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                    if (x > 705 * (displayWidth / 1920) and x < 740 * (displayWidth / 1920) and  #Bonnie difficulty left arrow change
                            y < 750 * (displayHeight / 1080) and y > 691 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        if Bunny[1] == 0:
                            break
                        Bunny[1] -= 1
                        outputText = f'Bonnie: {Bunny[1]}'
                        var.set(outputText)
                    if (x > 880 * (displayWidth / 1920) and x < 918 * (displayWidth / 1920) and  #Bonnie difficulty right arrow change
                            y < 750 * (displayHeight / 1080) and y > 691 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        if Bunny[1] == 20:
                            break
                        Bunny[1] += 1
                        outputText = f'Bonnie: {Bunny[1]}'
                        var.set(outputText)
                    if (x > 1009 * (displayWidth / 1920) and x < 1044 * (displayWidth / 1920) and  #Chica difficulty left arrow change
                            y < 750 * (displayHeight / 1080) and y > 691 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        if Chicken[1] == 0:
                            break
                        Chicken[1] -= 1
                        outputText = f'Chica: {Chicken[1]}'
                        var.set(outputText)
                    if (x > 1187 * (displayWidth / 1920) and x < 1222 * (displayWidth / 1920) and  #Chica difficulty right arrow change
                            y < 750 * (displayHeight / 1080) and y > 691 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        if Chicken[1] == 20:
                            break
                        Chicken[1] += 1
                        outputText = f'Chica: {Chicken[1]}'
                        var.set(outputText)
                    if (x > 1615 * (displayWidth / 1920) and x < 1839 * (displayWidth / 1920) and  #Sounds button modifications
                            y < 953 * (displayHeight / 1080) and y > 897 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        if sounds == 1:
                            menu = 3
                            image = Image.open("desktopShiftMenuNOSOUNDS.png")
                            resized_image = image.resize((displayWidth, displayHeight))
                            img.image = ImageTk.PhotoImage(resized_image)
                            label.config(image=img.image, bg="grey")
                            sounds = 0
                            outputText = 'sounds: OFF'
                            var.set(outputText)
                        else:
                            menu = 1
                            image = Image.open("desktopShiftMenu.png")
                            resized_image = image.resize((displayWidth, displayHeight))
                            img.image = ImageTk.PhotoImage(resized_image)
                            label.config(image=img.image, bg="grey")
                            sounds = 1
                            outputText = 'sounds: ON'
                            var.set(outputText)
                    if (x > 1615 * (displayWidth / 1920) and x < 1839 * (displayWidth / 1920) and  #Settings
                            y < 848 * (displayHeight / 1080) and y > 785 * (displayHeight / 1080) and menu != 2 and menu != 0):
                        menu = 2
                        image = Image.open("Settings.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                    if (x > 1685 * (displayWidth / 1920) and x < 1880 * (displayWidth / 1920) and  #Settings back button
                            y < 1069 * (displayHeight / 1080) and y > 985 * (displayHeight / 1080) and menu == 2):
                        if sounds == 1:
                            menu = 1
                            image = Image.open("desktopShiftMenu.png")
                            resized_image = image.resize((displayWidth, displayHeight))
                            img.image = ImageTk.PhotoImage(resized_image)
                            label.config(image=img.image, bg="grey")
                        else:
                            menu = 3
                            image = Image.open("desktopShiftMenuNOSOUNDS.png")
                            resized_image = image.resize((displayWidth, displayHeight))
                            img.image = ImageTk.PhotoImage(resized_image)
                            label.config(image=img.image, bg="grey")
                        break
                    if (x > 1090 * (displayWidth / 1920) and x < 1156 * (displayWidth / 1920) and  #Decrease kindness
                            y < 362 * (displayHeight / 1080) and y > 260 * (displayHeight / 1080) and menu == 2):
                        if initialKindness > 0:
                            initialKindness -= 1
                            outputText = f'kindness: {initialKindness}'
                            var.set(outputText)
                    if (x > 1167 * (displayWidth / 1920) and x < 1229 * (displayWidth / 1920) and  #Increase kindness
                            y < 362 * (displayHeight / 1080) and y > 260 * (displayHeight / 1080) and menu == 2):
                        initialKindness += 1
                        outputText = f'kindness: {initialKindness}'
                        var.set(outputText)
                    if (x > 39 * (displayWidth / 1920) and x < 764 * (displayWidth / 1920) and  #no door lights
                            y < 548 * (displayHeight / 1080) and y > 453 * (displayHeight / 1080) and menu == 2):
                        if nodoorlights == 0:
                            nodoorlights = 1
                            outputText = 'No door lights enabled'
                            var.set(outputText)
                        else:
                            nodoorlights = 0
                            outputText = 'No door lights disabled'
                            var.set(outputText)
                    if (x > 37 * (displayWidth / 1920) and x < 764 * (displayWidth / 1920) and  #infinite power
                            y < 729 * (displayHeight / 1080) and y > 642 * (displayHeight / 1080) and menu == 2):
                        if infinitepower == 0:
                            infinitepower = 1
                            outputText = 'infinite power enabled'
                            var.set(outputText)
                        else:
                            infinitepower = 0
                            outputText = 'infinite power disabled'
                            var.set(outputText)
                    if (x > 369 * (displayWidth / 1920) and x < 428 * (displayWidth / 1920) and  #subtracting time by an hour
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer >= 0):
                        initialTimer -= 900000 * 4 #An hour decrease
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 453 * (displayWidth / 1920) and x < 508 * (displayWidth / 1920) and  #subtracting time by 10 minutes
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer >= 0):
                        initialTimer -= 600000 #A 10 minute decrease
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 530 * (displayWidth / 1920) and x < 585 * (displayWidth / 1920) and  #subtracting time by a minute
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer >= 0):
                        initialTimer -= 60000  #A 1 minute decrease
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 628 * (displayWidth / 1920) and x < 690 * (displayWidth / 1920) and  #adding time by a minute
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer <= 86400000):
                        initialTimer += 60000 #A minute increase
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 708 * (displayWidth / 1920) and x < 767 * (displayWidth / 1920) and  #adding time by 10 minutes
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer <= 86400000):
                        initialTimer += 600000 #A 10 minute increase
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 788 * (displayWidth / 1920) and x < 841 * (displayWidth / 1920) and  #adding time by an hour
                            y < 924 * (displayHeight / 1080) and y > 829 * (displayHeight / 1080) and menu == 2 and initialTimer <= 86400000):
                        initialTimer += 900000 * 4  #An hour increase
                        outputText = f'Time: {initialTimer}'
                        var.set(outputText)
                    if (x > 1618 * (displayWidth / 1920) and x < 1810 * (displayWidth / 1920) and  #start game
                            y < 1068 * (displayHeight / 1080) and y > 1002 * (displayHeight / 1080) and menu != 2):
                        image = Image.open("CAM1A3_FBC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        timer = initialTimer
                        outputText = ''
                        var.set(outputText)
                        gamestart = 1
                        menu = 0

                        root.after(timer, gametimer)
                    break

                if (x > 1555 * (displayWidth/1920) and x < 1611 * (displayWidth/1920) and #showstage
                    y < 647 * (displayHeight/1080) and y > 616 * (displayHeight/1080)):
                    if Bear[0] != 0:
                        image = Image.open("CAM1A0.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bunny[0] != 0 and Chicken[0] != 0:
                        image = Image.open("CAM1A1_F.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bunny[0] != 0:
                        image = Image.open("CAM1A2_FC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] != 0:
                        image = Image.open("CAM1A2_FB.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break

                    image = Image.open("CAM1A3_FBC.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")

                if (x > 1527 * (displayWidth/1920) and x < 1587 * (displayWidth/1920) and #diner
                    y < 723 * (displayHeight/1080) and y > 684 * (displayHeight/1080)):
                    if Bunny[0] == 1 and Chicken[0] == 1 and Bear[0] == 1:
                        image = Image.open("CAM1B3_FBC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bunny[0] == 1 and Chicken[0] == 1:
                        image = Image.open("CAM1B2_BC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bunny[0] == 1 and Bear[0] == 1:
                        image = Image.open("CAM1B2_FB.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] == 1 and Bear[0] == 1:
                        image = Image.open("CAM1B2_FC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break

                    if Bunny[0] == 1:
                        image = Image.open("CAM1B1_B.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bear[0] == 1:
                        image = Image.open("CAM1B1_F.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] == 1:
                        image = Image.open("CAM1B1_C.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM1B0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")

                if (x > 1384 * (displayWidth/1920) and x < 1447 * (displayWidth/1920) and #parts & service
                    y < 766 * (displayHeight/1080) and y > 724 * (displayHeight/1080)):
                    if Bunny[0] == 2:
                        image = Image.open("CAM51B.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM50.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1482 * (displayWidth/1920) and x < 1545 * (displayWidth/1920) and #cove
                    y < 833 * (displayHeight/1080) and y > 795 * (displayHeight/1080)):
                    image = Image.open("CAM1C0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1839 * (displayWidth/1920) and x < 1902 * (displayWidth/1920) and #restrooms
                    y < 765 * (displayHeight/1080) and y > 723 * (displayHeight/1080)):
                    if Chicken[0] == 2 and Bear[0] == 2:
                        image = Image.open("CAM72_FC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] == 2:
                        image = Image.open("CAM71_C.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bear[0] == 2:
                        image = Image.open("CAM71_F.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM7.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1832 * (displayWidth/1920) and x < 1905 * (displayWidth/1920) and #kitchen
                    y < 957 * (displayHeight/1080) and y > 911 * (displayHeight/1080)):
                    if Chicken[0] == 3:
                        if sounds == 1:
                            playsound("Five Night's At Freddy's - Kitchen Noise 1.mp3", block=False)
                    image = Image.open("CAM6.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1556 * (displayWidth/1920) and x < 1615 * (displayWidth/1920) and #left hall
                    y < 986 * (displayHeight/1080) and y > 951 * (displayHeight/1080)):
                    if Bunny[0] == 3:
                        image = Image.open("CAM2A1B.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM2A0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1552 * (displayWidth/1920) and x < 1619 * (displayWidth/1920) and #left corner
                    y < 1042 * (displayHeight/1080) and y > 1008 * (displayHeight/1080)):
                    if Bunny[0] == 5:
                        image = Image.open("CAM2B1B.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM2B0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1440 * (displayWidth/1920) and x < 1503 * (displayWidth/1920) and #supply closet
                    y < 963 * (displayHeight/1080) and y > 925 * (displayHeight/1080)):
                    if Bunny[0] == 4:
                        image = Image.open("CAM31B.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM30.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1698 * (displayWidth/1920) and x < 1761 * (displayWidth/1920) and #right hall
                    y < 988 * (displayHeight/1080) and y > 954 * (displayHeight/1080)):
                    if Chicken[0] == 4:
                        image = Image.open("CAM4A1_C.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] == 5 and Bear[0] == 4:
                        image = Image.open("CAM4A2_FCC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bear[0] == 4:
                        image = Image.open("CAM4A1_F.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Chicken[0] == 5:
                        image = Image.open("CAM4A1_CC.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    image = Image.open("CAM4A0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
                if (x > 1695 * (displayWidth/1920) and x < 1762 * (displayWidth/1920) and #right corner
                    y < 1046 * (displayHeight/1080) and y > 1007 * (displayHeight/1080)):
                    if Chicken[0] == 6:
                        image = Image.open("CAM4B1_C.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break
                    if Bear[0] == 4:
                        image = Image.open("CAM4B1_F.png")
                        resized_image = image.resize((displayWidth, displayHeight))
                        img.image = ImageTk.PhotoImage(resized_image)
                        label.config(image=img.image, bg="grey")
                        break

                    image = Image.open("CAM4B0.png")
                    resized_image = image.resize((displayWidth, displayHeight))
                    img.image = ImageTk.PhotoImage(resized_image)
                    label.config(image=img.image, bg="grey")
    except Empty:
        pass

movement_after_idB = [None]
movement_after_idC = [None]
mouse_after_id = [None]
cheat_check_id = [None]
movement_after_idB[0] = root.after(5000, movement_tickB)
movement_after_idC[0] = root.after(5000, movement_tickC)
mouse_after_id[0] = root.after(300, mouse_tick)
cheat_check_id[0] = root.after(60000, cheat_check)
#process_mouse_events()

label.pack()    #CAM1A3_FBC (showstage)
label1.pack()   #Right door
label2.pack()   #Left door
label3.pack()   #door0light0 Right
label4.pack()   #door0light0 Left


root.mainloop()
